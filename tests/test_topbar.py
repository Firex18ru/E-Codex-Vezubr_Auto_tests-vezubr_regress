from contextlib import contextmanager
from urllib.parse import urlsplit

import allure
import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.settings_page import Settings
from pages.settings_page import PersonalSettingsParams
from pages.topbar import TopBar


def _open_sidebar(sidebar, group):
    if not any(item.is_displayed() for item in sidebar.driver.find_elements(By.XPATH, group["xpath"])):
        sidebar.click_button(sidebar.sidebar_button)


def _open_personal_settings(sidebar, settings):
    if urlsplit(sidebar.driver.current_url).path != "/settings/personal":
        _open_sidebar(sidebar, sidebar.directories_hover)
        sidebar.move_and_click(sidebar.directories_hover, sidebar.settings_button, do_assert=True)
    settings.get_element(settings.customizing_top_menu)


def _selection(label):
    return {
        "name": f"Выбранный пункт «{label}»",
        "xpath": f"//div[contains(@class,'topNavControl__select')]//li[@title='{label}']",
    }


def _check_pin(settings, topbar, label, tab, enabled):
    wait_type = "visible" if enabled else "invisibility"
    settings.get_element(_selection(label), wait_type=wait_type)
    settings.refresh_page()
    settings.get_element(settings.customizing_top_menu)
    topbar.get_element(tab, wait_type=wait_type)


@contextmanager
def _pinned_tabs(sidebar, topbar, tabs):
    settings = PersonalSettingsParams(sidebar.driver)
    _open_personal_settings(sidebar, settings)
    added = []
    try:
        for label, tab in tabs:
            if settings.driver.find_elements(By.XPATH, _selection(label)["xpath"]):
                topbar.get_element(tab, wait_type="visible")
                continue
            settings.dropdown_without_input(settings.customizing_top_menu, label)
            added.append((label, tab))
            _check_pin(settings, topbar, label, tab, enabled=True)
        yield
    finally:
        if added:
            _open_personal_settings(sidebar, settings)
            for label, tab in reversed(added):
                if settings.driver.find_elements(By.XPATH, _selection(label)["xpath"]):
                    settings.dropdown_without_input(settings.customizing_top_menu, label)
                    _check_pin(settings, topbar, label, tab, enabled=False)


@allure.story("Extended test")
@allure.feature('Верхнее меню')
@allure.description('ЛКЗ. Настройка верхнего меню и переходы по разделам')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)
def test_topbar_lkz(base_fixture, domain):
    base, sidebar = base_fixture
    tb = TopBar(base.driver)
    with _pinned_tabs(sidebar, tb, (
        ("Мониторинг FTL Заявок", tb.delivery_monitor_button),
        ("Задания", tb.assignments_hover_lkz),
    )):
        tb.click_button(tb.delivery_monitor_button)
        WebDriverWait(base.driver, 10).until(EC.url_matches(r"/request-monitor(?:[/?#]|$)"))
        tb.open_menu_item(tb.assignments_hover_lkz, tb.tasks_list_button)

        _open_sidebar(sidebar, sidebar.new_order_hover_lkz)
        sidebar.move_and_click(sidebar.new_order_hover_lkz, sidebar.new_delivery_request_button, do_assert=True)
        _open_sidebar(sidebar, sidebar.requests_hover)
        sidebar.move_and_click(sidebar.requests_hover, sidebar.cdr_active_list_button, do_assert=True)

    # Список заявок доступен из бокового меню. Возможность закрепления проверяется отдельно.
    with _pinned_tabs(sidebar, tb, (("Заявки", tb.requests_hover),)):
        tb.open_menu_item(tb.requests_hover, tb.cdr_active_list_button)


@allure.story("Extended test")
@allure.feature('Верхнее меню')
@allure.description('ЛКЭ. Настройка верхнего меню и переходы по закреплённым разделам')
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)
def test_topbar_lke(base_fixture, domain):
    base, sidebar = base_fixture
    tb = TopBar(base.driver)
    with _pinned_tabs(sidebar, tb, (
        ("Контрагенты", tb.contractor_hover),
        ("Реестры", tb.registries_hover),
        ("Документы ЭПД", tb.documents_hover),
        ("Справочники", tb.directories_hover),
    )):
        tb.open_menu_item(tb.contractor_hover, tb.clients_list_button)
        tb.open_menu_item(tb.registries_hover, tb.registries_client_list_button)
        tb.open_menu_item(tb.documents_hover, tb.ezz_list_button)
        tb.open_menu_item(tb.directories_hover, tb.addresses_list_button)


@allure.story("Extended test")
@allure.feature('Верхнее меню')
@allure.description('ЛКП. Тест верхнего меню: переход по всем вкладкам, '
                    'ожидание прогрузки, проверка вкладки по названию')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_topbar_lkp(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    time.sleep(5)

    # Закрываем уведомление о необходимости ЭПД
    base.close_epd_registration_modal()

    # Переход в раздел 'Настройки'
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.settings_button,
                           do_assert=True)

    time.sleep(2)
    settings = Settings(base.driver)
    # переход в таб 'Настройки компании'
    settings.click_button(settings.custom_fields_tab)
    settings.click_button(settings.personal_settings_tab)

    # добавление разделов верхнего меню №3
    add_param = PersonalSettingsParams(base.driver)
    add_param.dropdown_without_input(add_param.customizing_top_menu, option_text='Рейсы OLD версия')
    time.sleep(1)
    add_param.refresh_page()
    time.sleep(3)
    add_param.dropdown_without_input(add_param.customizing_top_menu, option_text='Профиль')
    time.sleep(1)
    add_param.refresh_page()
    time.sleep(3)
    add_param.dropdown_without_input(add_param.customizing_top_menu, option_text='Настройки')
    time.sleep(1)
    add_param.refresh_page()
    time.sleep(3)

    # переход по вкладкам верхнего меню №3
    tb = TopBar(base.driver)
    tb.click_button(tb.orders_old_hover)
    time.sleep(1)
    tb.click_button(tb.ftl_active_list_button, do_assert=True)
    time.sleep(1)
    tb.click_button(tb.profile_button, do_assert=True)
    time.sleep(1)
    tb.click_button(tb.settings_button, do_assert=True)
    time.sleep(1)

    add_param.refresh_page()
    time.sleep(3)

    # Переход в раздел 'Настройки'
    sidebar.click_button(sidebar.sidebar_button)
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.settings_button,
                           do_assert=True)
    time.sleep(2)

    # переход в таб 'Настройки компании'
    settings.click_button(settings.custom_fields_tab)
    settings.click_button(settings.personal_settings_tab)

    # удаление разделов верхнего меню №3
    add_param = PersonalSettingsParams(base.driver)
    add_param.dropdown_without_input(add_param.customizing_top_menu, option_text='Рейсы OLD версия')
    time.sleep(1)
    add_param.refresh_page()
    time.sleep(3)
    add_param.dropdown_without_input(add_param.customizing_top_menu, option_text='Профиль')
    time.sleep(1)
    add_param.refresh_page()
    time.sleep(3)
    add_param.dropdown_without_input(add_param.customizing_top_menu, option_text='Настройки')
    time.sleep(1)
    add_param.refresh_page()
    time.sleep(3)


@allure.story("Extended test")
@allure.feature('Верхнее меню')
@allure.description('ЛКЭ. Тест верхнего меню: переход по вкладкам Инструкции и ТП, '
                    'ожидание прогрузки, проверка вкладки по названию')
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_topbar2_lke(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # переход по вкладкам верхнего меню
    tb = TopBar(base.driver)
    time.sleep(1)
    tb.click_button(tb.instructions_hover)
    tb.click_button(tb.instructions_client_button)
    sidebar.switch_to_original_window()
    time.sleep(1)
    tb.click_button(tb.instructions_hover)
    tb.click_button(tb.instructions_producer_button)
    sidebar.switch_to_original_window()
    time.sleep(1)
    tb.click_button(tb.instructions_hover)
    tb.click_button(tb.instructions_dispatcher_button)
    sidebar.switch_to_original_window()
    time.sleep(1)
    tb.click_button(tb.instructions_hover)
    tb.click_button(tb.instructions_app_button)
    sidebar.switch_to_original_window()
    time.sleep(1)
    tb.click_button(tb.instructions_hover)
    tb.click_button(tb.faq_button)
    sidebar.switch_to_original_window()
    time.sleep(1)
    tb.click_button(tb.instructions_hover)
    tb.click_button(tb.registration_EPD)
    sidebar.switch_to_original_window()
    time.sleep(1)
    tb.click_button(tb.instructions_hover)
    tb.click_button(tb.working_EPD)
    sidebar.switch_to_original_window()
    time.sleep(1)

    tb.click_button(tb.technical_support_hover)
    tb.click_button(tb.create_appeal)
    time.sleep(1)
    sidebar.switch_to_original_window()
    time.sleep(1)
    tb.click_button(tb.technical_support_hover)
    tb.click_button(tb.chat_bot)
    sidebar.switch_to_original_window()
    time.sleep(1)







