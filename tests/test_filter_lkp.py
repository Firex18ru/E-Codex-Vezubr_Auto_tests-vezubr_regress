import time
import allure
import pytest
from pages.filters_gm_lkz_lke_page import GmFilters
from pages.contractor_list_page import ContractorList
from pages.profile_page import *


@allure.story("Extended")
@allure.feature('Фильтры')
@allure.description('ЛКП, Тестирование: фильтры в разделе "Отправления"')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_filter_departures_lkp(base_fixture, domain, request):
    base, sidebar = base_fixture

    with allure.step("Переходим на вкладку 'Отправления'"):
        sidebar.click_button(sidebar.dispatch_list_button, do_assert=True, wait="lst")
        add = GmFilters(base.driver)

    with allure.step("Проверка фильтра 'Номер рейса'"):
        add.input_in_field(add.flight_number, "R-25-43546-2449-1", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="2448445360000")
        add.verify_text_on_page(text="2448445370000", should_exist=False)
        add.backspace_and_input(add.flight_number, "")

    with allure.step("Проверка фильтра 'По заданию №'"):
        add.input_in_field(add.according_task, "2448445350000", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="R-25-40816-2449-1")
        add.verify_text_on_page(text="R-25-40815-2449-1", should_exist=False)
        add.backspace_and_input(add.according_task, "")

    with allure.step("Проверка фильтров 'Адрес отправления/доставки'"):
        add.input_in_field(add.departure_address, "оружейная")
        time.sleep(2)
        add.verify_text_on_page(text="2448436050000")
        add.verify_text_on_page(text="2448000045450", should_exist=False)
        add.backspace_and_input(add.departure_address, "")
        add.input_in_field(add.delivery_address, "сыктывкар")
        time.sleep(2)
        add.verify_text_on_page(text="2448000045450")
        add.verify_text_on_page(text="2448445340000", should_exist=False)
        add.backspace_and_input(add.delivery_address, "")

    with allure.step("Проверка фильтра 'Статус'"):
        add.click_button(add.status)
        time.sleep(2)
        add.click_button(add.waiting_shipment)
        time.sleep(2)
        add.verify_text_on_page(text="2448445640000")
        add.verify_text_on_page(text="2448436320000", should_exist=False)

        add.refresh_page()
        time.sleep(2)

        add.move_to_element(add.status_modified)
        time.sleep(2)
        add.click_on_the_cross(add.cross_status_dispatch)


@allure.story("Extended")
@allure.feature('Фильтры')
@allure.description('ЛКЗ, Тестирование: фильтры в разделе "Контрагенты"')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_filter_contractor_lkp(base_fixture, domain, request):
    base, sidebar = base_fixture

    with allure.step("Переходим на вкладку 'Заказчики'"):
        sidebar.move_and_click(move_to=sidebar.contractor_hover, click_to=sidebar.clients_list_button,
                           do_assert=True, wait="lst")
        add = ContractorList(base.driver)

    with allure.step("Проверка фильтра 'ИНН'"):
        add.input_in_field(add.contractor_inn, "312362")
        time.sleep(2)
        add.verify_text_on_page(text="3123625054", should_exist=True)
        add.verify_text_on_page(text="Auto LKZ", should_exist=True)
        add.verify_text_on_page(text="5178860124", should_exist=False)
        add.verify_text_on_page(text="Auto LKE", should_exist=False)
        add.backspace_and_input(add.contractor_inn, "")

        add.input_in_field(add.contractor_inn, "60124")
        time.sleep(2)
        add.verify_text_on_page(text="5178860124", should_exist=True)
        add.verify_text_on_page(text="Auto LKE", should_exist=True)
        add.verify_text_on_page(text="3123625054", should_exist=False)
        add.verify_text_on_page(text="Auto LKZ", should_exist=False)
        add.backspace_and_input(add.contractor_inn, "")

    with allure.step("Проверка фильтра 'Наименование клиента'"):
        add.input_in_field(add.contractor_name, "Auto LKZ")
        time.sleep(2)
        add.verify_text_on_page(text="3123625054", should_exist=True)
        add.verify_text_on_page(text="Auto LKE", should_exist=False)
        add.verify_text_on_page(text="5178860124", should_exist=False)
        add.backspace_and_input(add.contractor_name, "")

        add.input_in_field(add.contractor_name, "Auto LKE")
        time.sleep(2)
        add.verify_text_on_page(text="5178860124", should_exist=True)
        add.verify_text_on_page(text="Auto LKZ", should_exist=False)
        add.verify_text_on_page(text="3123625054", should_exist=False)
        add.backspace_and_input(add.contractor_name, "")


@allure.story("Extended")
@allure.feature('Фильтры')
@allure.description('ЛКП, Тестирование: фильтры в разделе "Пользователи"')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)
def test_filter_users_lkp(base_fixture, domain):
    base, sidebar = base_fixture

    with allure.step("Переход в таб 'Пользователи'"):
        sidebar.click_button(sidebar.profile_button, do_assert=True)
        profile = Profile(base.driver)
        profile.click_button(profile.users_tab)

    with allure.step("Включение всех фильтров"):
        add = UsersFilter(base.driver)
        add.enable_user_filters()

    with allure.step("Проверка фильтра 'ФИО'"):
        with add.expect_users(
            included=('Зотов', 'zotov@mail.ru'),
            excluded=('e20251129110537@mail.ru', 'e20240208094824@mail.ru'),
        ):
            add.input_in_field(add.fio_filter, value='зотов')

    with allure.step("Проверка фильтра 'Тип'"):
        with add.expect_users(
            included=('Ф-20250819192856', '879-50-37'),
            excluded=('838-54-84', '20251128194140'),
        ):
            add.dropdown_without_input(add.type_filter, option_text='Пользователь')
        with add.expect_users(
            included=('20251127111842', '175-61-89'),
            excluded=('zotov@mail.ru', '215-67-65'),
        ):
            add.dropdown_without_input(add.type_filter, option_text='API')
        with add.expect_users(
            excluded=('222-08-09', '215-67-65', '376-02-56', '593-24-50', 'zotov@mail.ru', '20251127111842'),
        ):
            add.dropdown_without_input(add.type_filter, option_text='Пользователь внутреннего контрагента')

    with allure.step("Проверка фильтра 'Роль'"):
        with add.expect_users(
            included=('auto@LKP.com', '125-65-02'),
            excluded=('377-93-90', '175-61-89'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.dispatcher_role)
        with add.expect_users(
            included=('377-93-90', 'vodilov@mail.ru'),
            excluded=('auto@LKP.com', '107-69-96'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.driver_dispatcher_role)
        with add.expect_users(
            included=('slavik@mail.ru', 'e20240208094824@mail.ru'),
            excluded=('e20251129213033@mail.ru', 'vodilov@mail.ru'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.manager_role)
        with add.expect_users(
            included=('649-86-30', '879-50-37'),
            excluded=('zotov@mail.ru', '838-54-84'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.administrator_role)
        with add.expect_users(
            included=('792-17-14', '235-84-71'),
            excluded=('e20250807144810@mail.ru', 'e20240208094824@mail.ru'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.logistician_role)
        with add.expect_users(
            included=('Офисный сотрудник',),
            excluded=('Ф-20251129110537', 'Ф-20250819192856'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.office_worker_role)

    with allure.step("Проверка фильтра 'Телефон'"):
        with add.expect_users(
            included=('zotov@mail.ru', 'Зотов'),
            excluded=('e20240208094824@mail.ru', 'e20251129110537@mail.ru'),
        ):
            add.input_in_field(add.phone_filter, value='91188')
        with add.expect_users(
            included=('e20251129110537@mail.ru', 'Ф-20251129110537'),
            excluded=('e20251129213033@mail.ru', 'e20251128194141@mail.ru'),
        ):
            add.input_in_field(add.phone_filter, value='9827921714')

    with allure.step("Проверка фильтра 'Email'"):
        with add.expect_users(
            included=('zotov@mail.ru', 'Зотов'),
            excluded=('auto@LKP.com', 'e20251129213033@mail.ru'),
        ):
            add.input_in_field(add.email_filter, value='zotov')
        with add.expect_users(
            included=('auto@LKP.com auto@LKP.com', '125-65-02'),
            excluded=('auto@LKE.com auto@LKE.com', 'el1234567890@mai.ru'),
        ):
            add.input_in_field(add.email_filter, value='auto@lkp.com')

    with allure.step("Проверка фильтра 'Подразделение'"):
        with add.expect_users(
            included=('e20240208094824@mail.ru', 'slavik@mail.ru'),
            excluded=('e20251129213033@mail.ru', 'e20240208094624@mail.ru'),
        ):
            add.click_button(add.subdivision_filter)
            add.click_button(add.subdivision_lkp)

























