import allure
import pytest
from uuid import uuid4
from pages.custom_field_param_page import CustomFieldParam
from pages.setting_page import Settings


def create_custom_field(settings, add_param, role, field_type):
    suffix = uuid4().hex[:12]
    russian_suffix = suffix.translate(str.maketrans("0123456789abcdef", "абвгдежзиклмнопр"))
    russian_name = f"Автотест {russian_suffix}"
    latin_name = f"autotest {suffix}"
    settings.click_button(settings.add_field)
    add_param.input_in_field(add_param.add_ru, russian_name)
    add_param.input_in_field(add_param.add_en, latin_name)
    add_param.dropdown_without_input(add_param.add_role, role)
    add_param.dropdown_without_input(add_param.add_type, field_type)
    add_param.click_button(add_param.click_save)
    add_param.assert_element_text(add_param.click_ok, wait_type="visible")
    add_param.click_button(add_param.click_ok)
    return russian_name, latin_name


@allure.story("Extended path test")
@allure.feature('Кастомные поля')
@allure.description('ЛКЭ. Создание полей')
@pytest.mark.order(1)
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_create_custom_field_lke(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    sidebar.click_button(sidebar.settings_button, do_assert=True)
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    add_param = CustomFieldParam(base.driver)
    create_custom_field(settings, add_param, "Договор", "Числовое значение")


@allure.story("Extended path test")
@allure.feature('Пользовательские поля')
@allure.description('ЛКЭ. Редактирование полей')
@pytest.mark.order(2)
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_edit_custom_field_lke(base_fixture, domain):
    base, sidebar = base_fixture

    sidebar.click_button(sidebar.settings_button, do_assert=True)
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    add_param = CustomFieldParam(base.driver)
    russian_name, latin_name = create_custom_field(settings, add_param, "Договор", "Числовое значение")
    settings.edit_custom_field(russian_name)
    add_param.assert_element_text(add_param.add_en, reference_value=latin_name, wait_type="visible")
    updated_name = f"{russian_name} новое"
    add_param.backspace_and_input(add_param.add_ru, updated_name)
    add_param.backspace_and_input(add_param.add_en, f"{latin_name} new")
    add_param.dropdown_without_input(add_param.add_role, "Заявка")
    add_param.dropdown_without_input(add_param.add_type, "Ввод нескольких значений")
    add_param.click_button(add_param.click_save)
    add_param.click_button(add_param.click_ok)
    settings.get_element(settings.custom_field_cell(updated_name), wait_type="visible")


@allure.story("Extended path test")
@allure.feature('Пользовательские поля')
@allure.description('ЛКЭ. Удаление полей')
@pytest.mark.order(3)
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_delete_custom_field_lke(base_fixture, domain):
    base, sidebar = base_fixture

    sidebar.click_button(sidebar.settings_button, do_assert=True)
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    add_param = CustomFieldParam(base.driver)
    russian_name, _ = create_custom_field(settings, add_param, "Заявка", "Ввод нескольких значений")
    settings.delete_custom_field(russian_name)


@allure.story("Extended path test")
@allure.feature('Пользовательские поля')
@allure.description('ЛКЭ. Создание полей')
@pytest.mark.order(4)
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_create_custom_field2_lke(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    sidebar.click_button(sidebar.settings_button, do_assert=True)
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    add_param = CustomFieldParam(base.driver)
    create_custom_field(settings, add_param, "Контрагент", "Текстовое значение")


@allure.story("Critical path test")
@allure.feature('Пользовательские поля')
@allure.description('ЛКЭ. Редактирование полей')
@pytest.mark.order(5)
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_edit_custom_field2_lke(base_fixture, domain):
    base, sidebar = base_fixture

    sidebar.click_button(sidebar.settings_button, do_assert=True)
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    add_param = CustomFieldParam(base.driver)
    russian_name, latin_name = create_custom_field(settings, add_param, "Контрагент", "Текстовое значение")
    settings.edit_custom_field(russian_name)
    add_param.assert_element_text(add_param.add_en, reference_value=latin_name, wait_type="visible")
    updated_name = f"{russian_name} новое"
    add_param.backspace_and_input(add_param.add_ru, updated_name)
    add_param.backspace_and_input(add_param.add_en, f"{latin_name} new")
    add_param.dropdown_without_input(add_param.add_role, "Рейс")
    add_param.dropdown_without_input(add_param.add_type, "Выбор из нескольких значений")
    add_param.click_button(add_param.click_meaning)
    add_param.input_in_field(add_param.unic_n, "1499")
    add_param.input_in_field(add_param.named_n, "1488")
    add_param.click_button(add_param.confirm_add)
    add_param.get_element(add_param.confirm_add, wait_type="invisibility")
    add_param.wait_for_choice("1499", "1488")
    add_param.click_button(add_param.click_save)
    add_param.click_button(add_param.click_ok)
    settings.get_element(settings.custom_field_cell(updated_name), wait_type="visible")


@allure.story("Critical path test")
@allure.feature('Пользовательские поля')
@allure.description('ЛКЭ. Удаление полей')
@pytest.mark.order(6)
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_delete_custom_field2_lke(base_fixture, domain):
    base, sidebar = base_fixture

    sidebar.click_button(sidebar.settings_button, do_assert=True)
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    add_param = CustomFieldParam(base.driver)
    russian_name, _ = create_custom_field(settings, add_param, "Контрагент", "Текстовое значение")
    settings.delete_custom_field(russian_name)
