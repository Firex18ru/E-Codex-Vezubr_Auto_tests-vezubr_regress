from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
import logging
from secrets import token_urlsafe
import time
from typing import NoReturn
from urllib.parse import urlsplit
from uuid import uuid4
import allure
from base.base_class import Base
import random
import re
import requests

from pages.login_page import Login
from pages.sidebar import SideBar


mail_log = logging.getLogger(__name__ + ".mail_tm")


class MailTmRequestError(RuntimeError):
    def __init__(self, endpoint, reason, *, retryable=False, retry_after=0, status=None):
        super().__init__(f"mail.tm {endpoint}: {reason}")
        self.retryable = retryable
        self.retry_after = retry_after
        self.status = status


class MailTmAPI:
    """Клиент временного ящика mail.tm для сценариев регистрации."""

    BASE_URL = "https://api.mail.tm"
    RETRYABLE_STATUSES = {429, 500, 502, 503, 504}

    def __init__(self):
        self.session = requests.Session()
        self.email = None
        self.password = None
        self.account_id = None
        self._received_message_ids = set()

    @staticmethod
    def _retry_after(response):
        value = response.headers.get("Retry-After")
        if not value:
            return 0
        if value.isdecimal():
            return int(value)
        try:
            retry_at = parsedate_to_datetime(value)
            if retry_at.tzinfo is None:
                retry_at = retry_at.replace(tzinfo=timezone.utc)
            return max(0, (retry_at - datetime.now(timezone.utc)).total_seconds())
        except (TypeError, ValueError, OverflowError):
            return 0

    def _request(self, method, path, *, attempts=3, deadline=None, **kwargs):
        endpoint = "/messages/{id}" if path.startswith("/messages/") else path
        for attempt in range(1, attempts + 1):
            remaining = 20 if deadline is None else deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(f"mail.tm {method} {endpoint}: исчерпано время ожидания")
            started = time.monotonic()
            try:
                response = self.session.request(
                    method, f"{self.BASE_URL}{path}",
                    timeout=(min(4, remaining / 2), min(8, remaining / 2)),
                    **kwargs,
                )
            except requests.RequestException as exc:
                reason = type(exc).__name__
                error = MailTmRequestError(
                    endpoint, reason, retryable=isinstance(exc, (requests.ConnectionError, requests.Timeout))
                )
            else:
                reason = str(response.status_code)
                error = MailTmRequestError(
                    endpoint, f"HTTP {reason}",
                    retryable=response.status_code in self.RETRYABLE_STATUSES,
                    retry_after=self._retry_after(response),
                    status=response.status_code,
                )
            mail_log.info(
                "account_id=%s method=%s endpoint=%s result=%s elapsed=%.3fs attempt=%d retry_after=%.1fs",
                self.account_id, method, endpoint, reason, time.monotonic() - started, attempt, error.retry_after,
            )
            if error.status is not None and 200 <= error.status < 300:
                try:
                    return response.json()
                except ValueError:
                    raise MailTmRequestError(endpoint, "ответ не содержит JSON") from None
            if not error.retryable or attempt == attempts:
                raise error
            delay = max(2 ** (attempt - 1), error.retry_after)
            if deadline is not None and time.monotonic() + delay >= deadline:
                raise error
            time.sleep(delay)

    def get_domains(self, page=1, **request_options):
        return self._request("GET", "/domains", params={"page": page}, **request_options)

    def create_account(self, max_retries=3):
        deadline = time.monotonic() + 40
        options = {"attempts": max_retries, "deadline": deadline}
        domains = self.get_domains(**options)["hydra:member"]
        domain = next(
            (item["domain"] for item in domains if item["isActive"] and not item["isPrivate"]),
            None,
        )
        if domain is None:
            raise MailTmRequestError("/domains", "нет активного публичного домена")

        credentials = {
            "address": f"vezubr{uuid4().hex}@{domain}",
            "password": token_urlsafe(18),
        }
        try:
            created = self._request("POST", "/accounts", json=credentials, **options)
        except MailTmRequestError as creation_error:
            if creation_error.status == 429 or not (creation_error.retryable or creation_error.status == 422):
                raise
            # После таймаута сервер мог создать ящик. Проверяем те же реквизиты.
            try:
                token = self._request("POST", "/token", json=credentials, **options)
            except (MailTmRequestError, TimeoutError):
                raise creation_error from None
            account_id = token["id"]
        else:
            account_id = created["id"]
            self.account_id = account_id
            token = self._request("POST", "/token", json=credentials, **options)

        self.account_id = account_id
        if token["id"] != account_id:
            raise MailTmRequestError("/token", "ID токена не совпадает с ID созданного ящика")
        auth = {"Authorization": f"Bearer {token['token']}"}
        current = self._request("GET", "/me", headers=auth, **options)
        if (
            current["id"] != account_id or current["address"] != credentials["address"]
            or current.get("isDisabled") or current.get("isDeleted")
        ):
            raise MailTmRequestError("/me", "токен не подтверждает активный созданный ящик")

        self.session.headers.update(auth)
        self.email = current["address"]
        self.password = credentials["password"]
        self._received_message_ids.clear()
        mail_log.info("stage=mailbox_ready account_id=%s domain=%s address_match=true", account_id, domain)
        return self.email

    def get_messages(self, page=1, **request_options):
        return self._request("GET", "/messages", params={"page": page}, **request_options)

    def get_message_by_id(self, message_id, **request_options):
        return self._request("GET", f"/messages/{message_id}", **request_options)

    def wait_for_message(self, timeout=60, interval=2, *, matches=None, stage="confirmation"):
        started = time.monotonic()
        deadline = started + timeout
        options = {"attempts": 1, "deadline": deadline}
        inspected = set(self._received_message_ids)
        last_error = None

        while time.monotonic() < deadline:
            delay = interval
            try:
                data = self.get_messages(**options)
                members = data["hydra:member"]
                mail_log.info(
                    "stage=%s account_id=%s members=%d total=%s waited=%.1fs",
                    stage, self.account_id, len(members), data.get("hydra:totalItems"), time.monotonic() - started,
                )
                for item in sorted(members, key=lambda member: member.get("createdAt", ""), reverse=True):
                    message_id = item["id"]
                    if message_id in inspected:
                        continue
                    message = self.get_message_by_id(message_id, **options)
                    inspected.add(message_id)
                    if matches is not None and not matches(message):
                        continue
                    self._received_message_ids.add(message_id)
                    mail_log.info(
                        "stage=%s account_id=%s result=received waited=%.1fs",
                        stage, self.account_id, time.monotonic() - started,
                    )
                    return message
            except MailTmRequestError as error:
                if not error.retryable:
                    raise
                last_error = error
                delay = max(interval, error.retry_after, 1)
            except TimeoutError:
                break
            time.sleep(min(delay, max(0, deadline - time.monotonic())))

        details = f"; последний временный сбой: {last_error}" if last_error else ""
        raise TimeoutError(f"mail.tm {stage}: письмо не получено за {time.monotonic() - started:.1f} с{details}")

    def wait_for_second_message(self, timeout=60, interval=2, *, matches=None):
        return self.wait_for_message(timeout, interval, matches=matches, stage="password_reset")

    @staticmethod
    def message_body(message):
        return unescape(" ".join([message.get("text") or "", *(message.get("html") or [])]))

    @classmethod
    def find_confirmation_code(cls, message):
        body = re.sub(r'<[^>]+>', ' ', cls.message_body(message))
        content = f"{message.get('subject') or ''} {body}"
        code = re.search(r"(?<![0-9])[0-9]{6}(?![0-9])", content)
        return code.group() if code else None

    def extract_confirmation_code(self, message):
        code = self.find_confirmation_code(message)
        if code is None:
            raise ValueError("mail.tm confirmation: в письме не найден шестизначный код")
        return code

    def extract_password_from_message(self, message):
        """Извлекает пароль из письма старого формата."""
        content = f"{message.get('subject') or ''} {self.message_body(message)}"
        result = re.search(r"(?:Пароль|Password)[:\s]+([a-zA-Z0-9]{6,20})", content, re.IGNORECASE)
        if result is None:
            result = re.search(r"\b[a-zA-Z0-9]{8,12}\b", content)
            if result is None:
                raise ValueError("mail.tm: в письме не найден пароль")
            return result.group()
        return result.group(1)


class Registration(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    sms_url = "https://cp.redsms.ru/"

    # Locators
    simple_registration_button = {
        "xpath": "(//button[@class='ant-btn wide margin-top-16 ant-btn-secondary'])[1]",
        "name": "simple_registration_button"
    }
    simple_lkz_button = {
        "xpath": "(//button[@type='button'])[1]",
        "name": "simple_lkz_button"
    }

    simple_lke_button = {
        "xpath": "(//button[@type='button'])[2]",
        "name": "simple_lke_button"
    }

    simple_lkp_button = {
        "xpath": "(//button[@type='button'])[3]",
        "name": "simple_lkp_button"
    }

    client_button = {
        "xpath": "//button[.//span[text()='Грузовладелец']]",
        "name": "client_button"
    }
    expeditor_button = {
        "xpath": "//button[.//span[text()='Экспедитор']]",
        "name": "expeditor_button"
    }
    producer_button = {
        "xpath": "//button[.//span[text()='Перевозчик']]",
        "name": "producer_button"
    }
    phone_input = {
        "xpath": "//input[@placeholder='+7 (___) ___-__-__']",
        "name": "phone_input"
    }
    privacy_policy_checkbox = {
        "xpath": "//label[@class='ant-checkbox-wrapper']",
        "name": "privacy_policy_checkbox"
    }
    get_code_button = {
        "xpath": "//button[@class='ant-btn ant-btn-primary']",
        "name": "get_code_button"
    }
    code_input = {
        "xpath": "//input[@class='ant-input']",
        "name": "code_input"
    }
    continue_button = {
        "xpath": "//button[.//span[text()='Продолжить']]",
        "name": "continue_button"
    }
    inn_input = {
        "xpath": "//input[@type='text']",
        "name": "inn_input"
    }
    kpp_input = {
        "xpath": "//label[span[normalize-space(.)='КПП']]//input[@type='text']",
        "name": "kpp_input"
    }
    inn_without_pending_check = {
        "xpath": (
            "//label[span[normalize-space(.)='ИНН компании или ИП']]"
            "[not(.//*[contains(concat(' ', normalize-space(@class), ' '), ' inn-check ')])]"
        ),
        "name": "Поле ИНН без активной проверки"
    }
    email_input = {
        "xpath": "(//input[@type='text'])[3]",
        "name": "email_input"
    }
    user_name_input = {
        "xpath": "(//input[@type='text'])[5]",
        "name": "user_name_input"
    }
    user_surname_input = {
        "xpath": "(//input[@type='text'])[6]",
        "name": "user_surname_input"
    }
    password_input = {
        "xpath": "//input[@type='password']",
        "name": "password_input"
    }
    repeat_password_input = {
        "xpath": "(//input[@type='password'])[2]",
        "name": "repeat_password_input"
    }
    complete_button = {
        "xpath": "//button[.//span[text()='Завершить регистрацию']]",
        "name": "complete_button",
        "reference_xpath": "//div[@class='ant-modal-confirm-content' and contains(text(), 'Вы успешно')]",
        "reference": (
            "Вы успешно зарегистрировались. Для входа в Личный кабинет необходимо "
            "подтвердить адрес электронной почты. Пройдите по ссылке в письме, отправленному Вам."
        )
    }
    ok_button = {
        "xpath": "//div[@class='ant-modal-confirm-btns']//button[@type='button']",
        "name": "calendar_ok_button"
    }
    registration_new_account = {
        "xpath": "//button[.//span[contains(text(), 'Регистрация Нового')]]",
        "name": "registration_new_account"
    }
    confirmation_code_input = {

        'xpath': "(//input[@type='text'])[1]",
        'name': "Confirmation code input"
    }
    confirm_button = {

        'xpath': "//button[normalize-space(.)='Подтвердить email']",
        'name': "Confirm button"
    }
    confirm_button_ok = {
        'xpath': "//div[@class='ant-modal-confirm-btns']//button[normalize-space(.)='OK']",
        'name': "Confirm_button_ok"
    }
    register_new_lk_button = {
        "xpath": "(//button[@class='ant-btn ant-btn-secondary'])[1]",
        "name": "register_new_lk_button"
    }

    lkp_button_by_link = {
        "xpath": "(//button[@type='button'])[3]",
        "name": "lkp_button_by_link"
    }

    reset_password_link = {
        "xpath": "//a[contains(text(),'Восстановление пароля')]",
        "name": "reset_password_link"
    }

    reset_email_input = {
        "xpath": "(//input[@type='text'])[1]",
        "name": "reset_email_input"
    }

    reset_submit_button = {
        "xpath": "(//button[@class='ant-btn ant-btn-primary'])[1]",
        "name": "reset_submit_button"
    }

    reset_close_popup_button = {
        "xpath": "(//button[@type='button'])[4]",
        "name": "reset_close_popup_button"
    }
    new_password_input = {
        "xpath": "//input[@type='password']",
        "name": "new_password_input"
    }

    confirm_new_password_input = {
        "xpath": "(//input[@type='password'])[2]",
        "name": "confirm_new_password_input"
    }

    reset_password_confirm_button = {
        "xpath": "(//button[@type='button'])[1]",
        "name": "reset_password_confirm_button"
    }

    reset_password_success_popup_close = {
        "xpath": "(//button[@class='ant-btn ant-btn-primary'])[1]",
        "name": "reset_password_success_popup_close"
    }

    """ Assert text extraction by INN wait clickable"""

    def verify_text_by_inn(self, inn_value: str, reference_value: str, wait_type: str = 'located') -> NoReturn:
        """
        Проверяет наличие и соответствие конкретного текста для строки таблицы, содержащей заданный ИНН,
        с выбором типа ожидания элемента.

        Parameters
        ----------
        inn_value : str
            ИНН, используемый для поиска соответствующей строки в таблице.
        reference_value : str
            Ожидаемый текст для сравнения, который должен точно совпадать с текстом элемента.
        wait_type : str, optional
            Тип ожидания элемента ('clickable', 'visible', 'located', 'find').

        Raises
        ------
        AssertionError
            Если текст элемента не соответствует ожидаемому значению.
        """
        element_info = {
            "name": f"Text for INN {inn_value} matching '{reference_value}'",
            "xpath": f"//tr[.//a[contains(text(), '{inn_value}')]]//div[contains(text(), '{reference_value}')]"
        }
        element = self.get_element(element_info, wait_type=wait_type)['element']
        time.sleep(0.5)  # Фиксированная задержка
        value_word = element.text
        with allure.step(title=f"Assert \"{value_word}\" == \"{reference_value}\""):
            assert value_word == reference_value, f"Expected '{reference_value}', but found '{value_word}'."
            print(f"Assert \"{value_word}\" == \"{reference_value}\"")

    @staticmethod
    def generate_kpp(inn: str) -> str:
        """Генерирует тестовый КПП для ИНН юридического лица."""
        if not re.fullmatch(r"[0-9]{10}", inn):
            raise ValueError("Для генерации КПП нужен десятизначный ИНН юрлица")

        return f"{inn[:4]}01{random.randint(1, 999):03d}"

    @staticmethod
    def generate_phone_number():
        # Выбираем префикс: либо "954", либо "955"
        prefix = random.choice(["954", "955"])

        # Генерируем 7 случайных цифр
        random_digits = ''.join(random.choices('0123456789', k=7))

        # Формируем полный номер телефона
        phone_number = prefix + random_digits

        return phone_number

    def create_temp_email(self, mail_api):
        """Создание временного почтового ящика"""
        return mail_api.create_account()

    def fill_registration_form(self, temp_email, first_name, last_name, password=None):
        """Заполнение формы регистрации"""
        if password is None:
            from pages.login import base_password
            password = base_password["password"]

        inn = self.generate_inn("entity")
        self.input_in_field(self.inn_input, inn, click_first=True)
        self.input_in_field(self.kpp_input, self.generate_kpp(inn))

        phone = self.generate_phone_number()
        self.input_in_field(self.phone_input, phone, click_first=True)
        self.click_button(self.privacy_policy_checkbox)
        self.input_in_field(self.email_input, temp_email)
        self.input_in_field(self.user_name_input, first_name)
        self.input_in_field(self.user_surname_input, last_name)
        self.input_in_field(self.password_input, password, safe=True)
        self.input_in_field(self.repeat_password_input, password, safe=True)
        self.get_element(self.inn_without_pending_check, wait_type="located")
        self.click_button(self.complete_button, do_assert=True)
        print(f"✅ Форма регистрации отправлена")

        # Закрытие попапа об успешной регистрации
        try:
            self.click_button(self.ok_button)
            print(f"✅ Попап об успешной регистрации закрыт")
            time.sleep(2)
        except:
            print(f" Попап не появился или уже был закрыт")

        return inn

    def confirm_email(self, mail_api):
        """Подтверждение email через код из письма"""
        message = mail_api.wait_for_message(timeout=60, matches=mail_api.find_confirmation_code)
        confirmation_code = mail_api.extract_confirmation_code(message)
        self.input_in_field(self.confirmation_code_input, confirmation_code, safe=True)
        self.click_button(self.confirm_button)
        confirmation_result = {
            "xpath": f"{self.confirm_button_ok['xpath']} | {Login.user_email_input['xpath']}",
            "name": "Диалог подтверждения email или форма входа",
        }
        result = self.get_element(confirmation_result, wait_type="clickable")["element"]
        if result.tag_name == "button":
            self.click_button(self.confirm_button_ok)
        self.get_element(Login.user_email_input, wait_type="clickable")
        print("✅ Email подтвержден")

    def login_to_lk(self, login, email, password):
        """Вход в личный кабинет"""
        time.sleep(3)
        login.input_in_field(login.user_email_input, email, safe=True)
        login.input_in_field(login.password_input, password, safe=True)
        login.click_button(login.login_button)
        time.sleep(10)

        sidebar = SideBar(self.driver)
        try:
            sidebar.get_element(sidebar.sidebar_button, wait_type='visible')
            print(f"✅ Вход в ЛК выполнен")
            return sidebar
        except Exception as e:
            screenshot_path = self.driver.get_screenshot_as_file(
                f"screenshots/login_failed_{time.strftime('%Y%m%d_%H%M%S')}.png"
            )
            allure.attach.file(screenshot_path, "Screenshot on login failure", allure.attachment_type.PNG)
            raise AssertionError(f"Не удалось подтвердить вход в ЛК: {e}")

    def logout_from_lk(self, sidebar):
        """Выход из личного кабинета"""
        try:
            sidebar.click_button(sidebar.exit_button)
            print("✅ Выполнен выход из ЛК")
            time.sleep(3)
        except Exception as e:
            print(f"⚠️ Не удалось выйти из ЛК: {e}")

    def reset_password_request(self, login, email):
        """Запрос на восстановление пароля"""
        login.registration_start()
        time.sleep(2)
        login.click_button(login.reset_password_link)
        time.sleep(2)
        login.input_in_field(login.reset_email_input, email)
        time.sleep(1)
        login.click_button(login.reset_submit_button)
        time.sleep(2)
        login.click_button(login.reset_close_popup_button)
        time.sleep(2)

    def extract_reset_link_from_email(self, mail_api, domain):
        """Извлекает ссылку сброса пароля из нового письма."""
        pattern = r"""https://enter\.vezubr\.(?:com|ru)/[^\s"'<>]*(?:reset|password)[^\s"'<>]*"""

        def find_link(message):
            return re.search(pattern, mail_api.message_body(message), re.IGNORECASE)

        reset_message = mail_api.wait_for_second_message(timeout=60, matches=find_link)
        reset_url = find_link(reset_message).group().rstrip(".,)")
        assert urlsplit(reset_url).hostname == f"enter.vezubr.{domain}", (
            "Ссылка для сброса пароля ведёт на другой стенд"
        )
        return reset_url

    def set_new_password(self, new_password):
        """Установка нового пароля"""
        self.input_in_field(self.new_password_input, new_password, safe=True)
        self.input_in_field(self.confirm_new_password_input, new_password, safe=True)
        self.click_button(self.reset_password_confirm_button)
        print("✅ Установлен новый пароль")
        time.sleep(2)
        try:
            self.click_button(self.reset_password_success_popup_close)
            print("✅ Попап подтверждения закрыт")
            time.sleep(2)
        except:
            print(" Попап не появился или уже был закрыт")
