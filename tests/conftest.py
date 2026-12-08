import time
import allure
import pytest
import requests
from utilities.generator_old_ftl import GeneratorFTL
from pages.login import accounts, admin_credentials
from tests.base_test import base_test_with_login, base_test_without_login, base_test_with_login_via_link
from tests.conftest_api import *
import json
import pathlib

FAILURES_DIR = pathlib.Path(__file__).resolve().parent.parent / "failures"

# Компактный слепок видимых интерактивных элементов страницы.
# Значения полей (value) намеренно не сохраняются, чтобы в файлы не попали пароли.
DIGEST_JS = """
const visible = e => e.getClientRects().length > 0
    && getComputedStyle(e).visibility !== 'hidden';
const clean = s => (s || '').replace(/\\s+/g, ' ').trim().slice(0, 70) || undefined;
const sel = 'input,button,a,select,textarea,[role=combobox],[role=option],'
          + '[role=checkbox],[role=switch],[role=tab],.ant-modal-title,h1,h2,h3,h4';
return [...document.querySelectorAll(sel)]
    .filter(visible)
    .slice(0, 400)
    .map(e => {
        const box = e.closest('.vz-form-item, .ant-form-item');
        const boxCls = box ? box.className : '';
        return {
            t: e.tagName.toLowerCase(),
            txt: clean(e.textContent),
            lbl: box ? clean(box.textContent) : undefined,
            ph: e.placeholder || undefined,
            role: e.getAttribute('role') || undefined,
            type: e.getAttribute('type') || undefined,
            title: e.getAttribute('title') || undefined,
            cls: (e.className && e.className.toString().replace(/\\s+/g, ' ').slice(0, 80)) || undefined,
            req: boxCls.includes('--required') || undefined,
            err: boxCls.includes('has-error') || undefined,
            dis: e.disabled || boxCls.includes('--disabled') || undefined
        };
    });
"""

import re
from selenium.webdriver.common.by import By

def _locator_diagnostics(driver, error_text):
    """Находит последний упавший XPath в тексте ошибки и описывает его совпадения."""
    found = re.findall(r"'xpath': (?:\"([^\"]+)\"|'([^']+)')", error_text)
    if not found:
        return None
    xp = next(g for g in found[-1] if g)
    try:
        els = driver.find_elements(By.XPATH, xp)
    except Exception as e:
        return {"xpath": xp, "error": str(e)[:200]}
    return {
        "xpath": xp,
        "count": len(els),
        "matches": [
            {
                "displayed": el.is_displayed(),
                "enabled": el.is_enabled(),
                "html": (el.get_attribute("outerHTML") or "")[:200],
            }
            for el in els[:10]
        ],
    }

def pytest_addoption(parser):
    parser.addoption("--domain", choices=['dev', 'com', 'ru'], action="store", default="com",
                     help="Set the domain for tests")


# Фикстура для базового URL API на основе домена
@pytest.fixture
def api_base_url(domain):
    return f"https://api.vezubr.{domain}/v1/api"


@pytest.fixture
def api_login(api_base_url):
    def _login(role: str):
        if role not in accounts:
            raise KeyError(f"Role '{role}' not found in accounts")

        login_url = f"{api_base_url}/user/login"
        payload = {
            "username": accounts[role]["email"],
            "password": accounts[role]["password"]
        }

        # Отправляем запрос на логин
        response = requests.post(login_url, json=payload)
        assert response.status_code == 200, f"Login failed for role {role}"

        # Получаем токен
        token = response.json().get("token")

        # Выводим сообщение о получении токена в консоль
        print(f"Token received for role '{role}'")

        # Логируем получение токена в Allure
        with allure.step(f"Token received for role '{role}'"):
            pass  # Шаг отображается в Allure, но без токена

        return token

    return _login


@pytest.fixture
def domain(request):
    return request.config.getoption("--domain")


@pytest.fixture
def base_fixture(request, domain):
    # Проверяем, используется ли отчет Allure
    allure_dir = request.config.getoption("--alluredir", default=None)

    # Проверяем, что param передан
    if not hasattr(request, 'param'):
        pytest.fail("base_fixture требует параметр (например, 'lkz', 'lke', 'via_link')")

    role = request.param

    # Логика для выбора базового теста
    if role == 'without_login':
        base, login = base_test_without_login(domain)
        base.allure_dir = allure_dir
    elif role == 'via_link':
        base, login = base_test_with_login_via_link(domain)
        base.allure_dir = allure_dir
    else:
        base, sidebar = base_test_with_login(domain, role)
        base.allure_dir = allure_dir

    # ✅ Один единственный yield — возвращаем нужное значение
    if role in ['without_login', 'via_link']:
        yield base, login
    else:
        yield base, sidebar

    # Закрываем драйвер ТОЛЬКО здесь — после скриншота
    if hasattr(base, 'driver') and base.driver is not None:
        try:
            base.driver.quit()
        except Exception as e:
            print(f"[WARNING] Ошибка при закрытии драйвера: {e}")
        finally:
            base.driver = None


# Хук для сохранения скриншота в случае провала теста
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    base_fixture = item.funcargs.get('base_fixture', None)

    if base_fixture:
        base, _ = base_fixture

        if report.when == "call" and report.failed and base:
            test_name = item.nodeid.replace("::", "_").replace("/", "_")
            try:
                base.get_screenshot(test_name)
            except Exception as e:
                print(f"[WARNING] Не удалось сделать скриншот для {test_name}: {e}")

            # Данные для разбора падения: URL, ошибка и дайджест страницы
            try:
                FAILURES_DIR.mkdir(exist_ok=True)
                digest = base.driver.execute_script(DIGEST_JS)
                digest = [{k: v for k, v in el.items() if v is not None} for el in digest]
                error_text = report.longreprtext
                data = {
                    "nodeid": item.nodeid,
                    "url": base.driver.current_url,
                    "page_title": base.driver.title,
                    "error": error_text[-3000:],
                    "failed_locator": _locator_diagnostics(base.driver, error_text),
                    "digest": digest,
                }
                (FAILURES_DIR / f"{test_name}.json").write_text(
                    json.dumps(data, ensure_ascii=False), encoding="utf-8"
                )
            except Exception as e:
                print(f"[WARNING] Не удалось сохранить дайджест для {test_name}: {e}")


@pytest.fixture
def admin_fixture(domain):
    """Фикстура специально для админки (открывает страницу логина админки)"""
    from base.base_class import Base

    base = Base.get_driver()

    # Открываем страницу логина админки
    admin_login_url = f"https://admin.vezubr.{domain}/login"
    base.driver.get(admin_login_url)

    yield base

    # Закрываем драйвер после теста
    if hasattr(base, 'driver') and base.driver is not None:
        try:
            base.driver.quit()
        except:
            pass
        finally:
            base.driver = None



