import time
import allure
import pytest
from setuptools.command.setopt import option_base
from pages.filters_gm_lkz_lke_page import GmFilters
from pages.contractor_list_page import ContractorList
from pages.profile_page import *
from pages.user_add_page import *


@allure.story("Critical")
@allure.feature('Фильтры')
@allure.description('ЛКЗ, Тестирование: фильтры в разделе "Задания"')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)  # Параметризация роли
def test_filter_assignment1_lkz(base_fixture, domain, request):
    base, sidebar = base_fixture

    with allure.step("Переходим на вкладку 'Задания'"):
        sidebar.move_and_click(move_to=sidebar.assignments_hover, click_to=sidebar.tasks_list_button)
        add = GmFilters(base.driver)

    with allure.step("Устанавливаем дату создания 'За все время'"):
        add.dropdown_without_input(add.required_search_by_date, "За все время")

    with allure.step("Добавляем все фильтры"):
        add.click_button(add.additional_filters)
        time.sleep(1)
        add.click_button(add.default_filters)
        time.sleep(1)
        add.click_button(add.add_filters_1)
        add.click_button(add.add_filters_2)
        add.click_button(add.add_filters_3)
        add.click_button(add.add_filters_4)
        add.click_button(add.add_filters_5)
        add.click_button(add.apply_filters)
        time.sleep(1)

    with allure.step("Проверка фильтра 'Номер заказа'"):
        add.input_in_field(add.order_number, "очень", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="важное")
        add.backspace_and_input(add.order_number, "")

    with allure.step("Проверка фильтра 'Отправитель'"):
        add.input_in_field(add.sender, "ВОРОНЕЖСКАЯ", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="11.06.2025 - 100")
        add.backspace_and_input(add.sender, "")

    with allure.step("Проверка фильтра 'Получатель'"):
        add.input_in_field(add.recipient, "ТОРГОВАЯ", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="Авто тест 1")
        add.backspace_and_input(add.recipient, "")

    with allure.step("Проверка фильтра 'Кому передать Заявку'"):
        add.to_whom_aplication()

    with allure.step("Проверка фильтров 'Регионы/города'"):
        add.filters_region()

    with allure.step("Проверка фильтра 'Статус"):
        add.click_button(add.task_status)
        add.click_button(add.task_status_created)
        time.sleep(2)
        add.verify_text_on_page(text='khgjhf', should_exist=True)
        add.verify_text_on_page(text='jdghfdgfd', should_exist=True)
        add.verify_text_on_page(text='шортики', should_exist=False)
        add.verify_text_on_page(text='dfyneahb', should_exist=False)

        # add.move_to_element(add.task_status, wait_type='located')
        # time.sleep(1)
        add.click_on_the_cross(add.task_cross)
        time.sleep(1)

        add.click_button(add.task_status)
        add.click_button(add.task_status_pick_pending)
        time.sleep(2)
        add.verify_text_on_page(text='восэм', should_exist=True)
        add.verify_text_on_page(text='выфавфы', should_exist=True)
        add.verify_text_on_page(text='jdghfdgfd', should_exist=False)
        add.verify_text_on_page(text='fhjcbvc', should_exist=False)

        # add.move_to_element(add.task_status)
        # time.sleep(1)
        add.click_on_the_cross(add.task_cross)
        time.sleep(1)

        add.click_button(add.task_status)
        add.click_button(add.task_status_in_progress)
        time.sleep(2)
        add.verify_text_on_page(text='dfyneahb', should_exist=True)
        add.verify_text_on_page(text='59779', should_exist=True)
        add.verify_text_on_page(text='выфавфы', should_exist=False)
        add.verify_text_on_page(text='4556747', should_exist=False)

        # add.move_to_element(add.task_status)
        # time.sleep(1)
        add.click_on_the_cross(add.task_cross)
        time.sleep(1)


@allure.story("Critical")
@allure.feature('Фильтры')
@allure.description('ЛКЗ, Тестирование: фильтры в разделе "Задания"')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)  # Параметризация роли
def test_filter_assignment2_lkz(base_fixture, domain, request):
    base, sidebar = base_fixture

    with allure.step("Переходим на вкладку 'Задания'"):
        sidebar.move_and_click(move_to=sidebar.assignments_hover, click_to=sidebar.tasks_list_button)
        add = GmFilters(base.driver)

    with allure.step("Устанавливаем дату создания 'За все время'"):
        add.dropdown_without_input(add.required_search_by_date, "За все время")

    with allure.step("Проверка фильтра 'Идентификатор адреса отправления'"):
        # У двух заданий №2946 разные адреса отправления и разные ключи строк.
        add.check_shipment_address_filter(
            add.dep_external_id, "ВЛК",
            included={
                "2439": "019e44d2-e02a-71ea-9ecc-8d5960c304e0",
                "2946": "019ffa21-b17c-7224-a5f3-45a971ac1492",
            },
            excluded={
                "2946": "019e40e1-ae69-7015-9070-6dcc1c905180",
                "Очень важное": "b8bdff2e-2cb8-4114-bdf4-e0a1d87e78b3",
            },
        )

    with allure.step("Проверка фильтра 'Идентификатор адреса доставки'"):
        add.check_shipment_address_filter(
            add.arr_external_id, "МРМ",
            included={"86412987": "019f8f9f-adbb-70b8-8d1f-c6cd6b8abfa5"},
            excluded={
                "Очень важное": "b8bdff2e-2cb8-4114-bdf4-e0a1d87e78b3",
                "567567": "9363e4e3-6fdd-4cb5-8b33-3e2f814ba150",
            },
        )


@allure.story("Extended")
@allure.feature('Фильтры')
@allure.description('ЛКЗ, Тестирование: фильтры в разделе "Отправления"')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)  # Параметризация роли
def test_filter_departures_lkz(base_fixture, domain, request):
    base, sidebar = base_fixture

    with allure.step("Переходим на вкладку 'Отправления'"):
        sidebar.move_and_click(move_to=sidebar.assignments_hover, click_to=sidebar.dispatch_list_button)
        add = GmFilters(base.driver)

    with allure.step("Проверка фильтра 'Номер рейса'"):
        add.input_in_field(add.flight_number, "R-25-173-2448-1", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="2448445390000")
        add.backspace_and_input(add.flight_number, "")

    with allure.step("Проверка фильтра 'По заданию №'"):
        add.input_in_field(add.according_task, "2448442650000", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="R-25-122-2448-1")
        add.backspace_and_input(add.according_task, "")

    with allure.step("Проверка фильтров 'Адрес отправления/доставки'"):
        add.filter_departures_address()

    with allure.step("Проверка фильтра 'Статус'"):
        add.filter_departure_status()


@allure.story("Extended")
@allure.feature('Фильтры')
@allure.description('ЛКЗ, Тестирование: фильтры в разделе "Грузоместа"')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)  # Параметризация роли
def test_filter_gm_lkz(base_fixture, domain, request):
    base, sidebar = base_fixture

    with allure.step("Переходим на вкладку 'Грузоместа'"):
        sidebar.move_and_click(move_to=sidebar.assignments_hover, click_to=sidebar.cargo_place_list_button)
        add = GmFilters(base.driver)

    with allure.step("сброс фильтров"):
        add.click_button_option(add.reset_filters, skip_if_not_clickable=True)

    with allure.step("Устанавливаем дату создания за все время"):
        add.dropdown_without_input(add.creation_date, "За все время")

    with allure.step("Проверка фильтра 'Номер рейса'"):
        add.input_in_field(add.flight_number, "R-25-173-2448-1")
        time.sleep(2)
        add.verify_text_on_page(text="2448445390000")
        add.backspace_and_input(add.flight_number, "")

    with allure.step("Проверка фильтра 'id ГМ партнера'"):
        add.input_in_field(add.partner_gm_id, "Тестовое ГМ", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="2448445650000")
        add.backspace_and_input(add.partner_gm_id, "")

    with allure.step("Проверка фильтра 'Тип ГМ'"):
        add.filter_type_gm()

    with allure.step("Проверка фильтра 'Наименование ГМ'"):
        add.input_in_field(add.name_gm, "Паллета new", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="2448445650000")
        add.backspace_and_input(add.name_gm, "")

    with allure.step("Проверка фильтра 'Адрес отправления'"):
        add.input_in_field(add.departure_address_gm, "Дзержинского", wait='lst')
        add.verify_text_on_page(text="2448445650000")
        add.backspace_and_input(add.departure_address_gm, "")

    with allure.step("Проверка фильтра 'Адрес доставки'"):
        add.input_in_field(add.delivery_address_gm, "Крылова", wait='lst')
        add.verify_text_on_page(text="2448445650000")
        add.backspace_and_input(add.delivery_address_gm, "")

    with allure.step("Проверка фильтра 'Номер накладной'"):
        add.input_in_field(add.invoice_number, "000000001", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="2448445650000")
        add.backspace_and_input(add.invoice_number, "")

    with allure.step("Проверка фильтра 'Номер WMS'"):
        add.input_in_field(add.wms_number, "000000002", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="2448445650000")
        add.backspace_and_input(add.wms_number, "")

    with allure.step("Проверка фильтра 'Bar Code'"):
        add.input_in_field(add.bar_code, "2448445650000", wait='lst')
        time.sleep(2)
        add.verify_text_on_page(text="Паллета new")
        add.backspace_and_input(add.bar_code, "")

    with allure.step("Проверка фильтров 'Регионы'"):
        add.filters_region_gm()


@allure.story("Extended")
@allure.feature('Фильтры')
@allure.description('ЛКЗ, Тестирование: фильтры в разделе "Контрагенты"')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)  # Параметризация роли
def test_filter_contractor_lkz(base_fixture, domain, request):
    base, sidebar = base_fixture

    with allure.step("Переходим на вкладку 'Подрядчики'"):
        sidebar.move_and_click(move_to=sidebar.contractor_hover, click_to=sidebar.producers_list_button,
                               do_assert=True, wait="lst")
        add = ContractorList(base.driver)
        add.move_to_element(add.contractor_role)
        time.sleep(2)
        add.click_on_the_cross(add.role_cross)
        time.sleep(2)

    with allure.step("Проверка фильтра 'ИНН'"):
        add.input_in_field(add.contractor_inn, "68831")
        time.sleep(2)
        add.verify_text_on_page(text="6883106209", should_exist=True)
        add.verify_text_on_page(text="Auto LKP", should_exist=True)
        add.verify_text_on_page(text="5178860124", should_exist=False)
        add.verify_text_on_page(text="Auto LKE", should_exist=False)
        add.backspace_and_input(add.contractor_inn, "")

    with allure.step("Проверка фильтра 'Наименование подрядчика'"):
        add.input_in_field(add.contractor_name, "Перевозчик")
        time.sleep(2)
        add.verify_text_on_page(text="ООО", should_exist=True)
        add.verify_text_on_page(text="5009112893", should_exist=True)
        add.verify_text_on_page(text="Auto LKP", should_exist=False)
        add.verify_text_on_page(text="Auto LKE", should_exist=False)
        add.backspace_and_input(add.contractor_name, "")

    with allure.step("Проверка фильтра 'Роль'"):
        # add.dropdown_with_input(add.contractor_role, option_text='Подрядчик', index=1, wait_type='located')
        add.click_button(add.contractor_role)
        time.sleep(1)
        add.click_button(add.first_role)
        time.sleep(2)
        add.verify_text_on_page(text="106209", should_exist=True)
        add.verify_text_on_page(text="112893", should_exist=True)
        add.verify_text_on_page(text="860124", should_exist=False)

        add.move_to_element(add.contractor_role_modified)
        time.sleep(2)
        add.click_on_the_cross(add.role_cross)
        time.sleep(2)

        # add.dropdown_with_input(add.contractor_role, option_text='Экспедитор')
        add.click_button(add.contractor_role)
        time.sleep(1)
        add.click_button(add.second_role)
        time.sleep(2)
        add.verify_text_on_page(text="860124", should_exist=True)
        add.verify_text_on_page(text="106209", should_exist=False)
        add.verify_text_on_page(text="112893", should_exist=False)

        add.move_to_element(add.contractor_role_modified)
        time.sleep(2)
        add.click_on_the_cross(add.role_cross)
        time.sleep(2)


@allure.story("Extended")
@allure.feature('Фильтры')
@allure.description('ЛКЗ, Тестирование: фильтры в разделе "Пользователи"')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)
def test_filter_users_lkz(base_fixture, domain):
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
            included=('Ф-20251125081918', '718-07-62'),
            excluded=('Ф-20251127111930', '940-02-50'),
        ):
            add.input_in_field(add.fio_filter, value='1918')

    with allure.step("Проверка фильтра 'Тип'"):
        with add.expect_users(
            included=('649-06-66', '0807144826'),
            excluded=('177-71-36', '1129110625'),
        ):
            add.dropdown_without_input(add.type_filter, option_text='Пользователь')
        with add.expect_users(
            included=('177-71-36', '1129110625'),
            excluded=('0807144826', '649-06-66'),
        ):
            add.dropdown_without_input(add.type_filter, option_text='API')
        with add.expect_users(
            excluded=('177-71-36', '1129110625', '0807144826', '649-06-66'),
        ):
            add.dropdown_without_input(add.type_filter, option_text='Пользователь внутреннего контрагента')

    with allure.step("Проверка фильтра 'Роль'"):
        with add.expect_users(
            included=('560-68-80', '125-65-01'),
            excluded=('177-71-36', '047-45-91'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.dispatcher_role)
        with add.expect_users(
            included=('278-29-40', '560-68-80'),
            excluded=('77-88', 'auto@lke.com'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.manager_role)
        with add.expect_users(
            included=('174-18-05', '802-49-36'),
            excluded=('278-29-40', '480-32-19'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.administrator_role)
        with add.expect_users(
            included=('177-71-36', '940-02-50'),
            excluded=('174-18-05', '560-68-80'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.logistician_role)
        with add.expect_users(
            included=('432-77-88', '099-45-00'),
            excluded=('177-71-36', '649-06-66'),
        ):
            add.click_button(add.role_filter)
            add.click_button(add.office_worker_role)

    with allure.step("Проверка фильтра 'Телефон'"):
        with add.expect_users(
            included=('086-13-00', 'e20251126193432'),
            excluded=('560-68-80', '432-77-88'),
        ):
            add.input_in_field(add.phone_filter, value='1300')
        with add.expect_users(
            included=('560-68-80', 'Середенко'),
            excluded=('432-77-88', '613-89-76'),
        ):
            add.input_in_field(add.phone_filter, value='921560')

    with allure.step("Проверка фильтра 'Email'"):
        with add.expect_users(
            included=('e20251126193432', '086-13-00'),
            excluded=('gfdsaddd@mail.ru', 'e20251129213121'),
        ):
            add.input_in_field(add.email_filter, value='e20251126193432')
        with add.expect_users(
            included=('auto@LKZ.com auto@LKZ.com', '125-65-01'),
            excluded=('auto@LKE.com auto@LKE.com', 'e20251126193432'),
        ):
            add.input_in_field(add.email_filter, value='auto@lkz.com')

    with allure.step("Проверка фильтра 'Подразделение'"):
        with add.expect_users(
            included=('432-77-88', '265-33-98'),
            excluded=('747-69-69', '802-49-36'),
        ):
            add.click_button(add.subdivision_filter)
            add.click_button(add.subdivision_one)
        with add.expect_users(
            included=('747-69-69', '427-74-70'),
            excluded=('432-77-88', '174-18-05'),
        ):
            add.click_button(add.subdivision_filter)
            add.click_button(add.subdivision_two)


@allure.story("Extended")
@allure.feature('Фильтры')
@allure.description('ЛКЗ, Тестирование: фильтры контрагентов в разделе прикрепления Пользователей')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)
def test_filter_user_responsible_lkz(base_fixture, domain):
    base, sidebar = base_fixture

    with allure.step("Переход в профиль Пользователя"):
        sidebar.click_button(sidebar.profile_button, do_assert=True)
        tb = Profile(base.driver)
        tb.click_button(tb.users_tab)
        tb.click_button(tb.user_link, wait="form")

    with allure.step("Открытие таблицы с контрагентами"):
        add = User(base.driver)
        add.click_button(add.add_responsible_button, wait="lst")
        add.click_button(add.producer_tab, wait="lst")
        cl = ContractorList(base.driver)
        auto_lkp = cl.responsible_contractor_row(inn="6883106209", name="Auto LKP")
        carrier = cl.responsible_contractor_row(inn="5009112893", name="Перевозчик")
        other_contractor = cl.responsible_contractor_row(inn="5178860124")

    with allure.step("Проверка фильтра 'ИНН'"):
        cl.check_responsible_filter(
            cl.contractor_inn, "68",
            included=auto_lkp,
            excluded=(other_contractor, cl.responsible_contractor_row(name="Перевозчик")),
        )

    with allure.step("Проверка фильтра 'Наименование исполнителя'"):
        cl.check_responsible_filter(
            cl.contractor_name, "перевоз",
            included=carrier,
            excluded=(other_contractor, cl.responsible_contractor_row(inn="6883106209")),
        )
    with allure.step("Закрытие окна назначения"):
        cl.click_button(cl.cancel_button)
        cl.get_element(cl.responsible_dialog, wait_type="invisibility")
