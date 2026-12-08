import allure
import pytest
from uuid import uuid4

from pages.custom_field_param_page import CustomFieldParam
from pages.setting_page import Settings


@pytest.fixture
def custom_fields(base_fixture):
    base, sidebar = base_fixture
    sidebar.click_button(sidebar.settings_button, do_assert=True)
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    return settings, CustomFieldParam(base.driver)


def save_field(form):
    form.click_button(form.click_save)
    form.click_button(form.click_ok)
    form.get_element(form.click_ok, wait_type="invisibility")


def create_field(settings, form, role, field_type, choices=()):
    suffix = uuid4().hex[:12]
    russian_suffix = suffix.translate(str.maketrans("0123456789abcdef", "абвгдежзиклмнопр"))
    russian_name = f"Автотест {russian_suffix}"
    latin_name = f"autotest {suffix}"
    settings.click_button(settings.add_field)
    form.input_in_field(form.add_ru, russian_name)
    form.input_in_field(form.add_en, latin_name)
    form.dropdown_without_input(form.add_role, role)
    form.dropdown_without_input(form.add_type, field_type)

    for number, name in choices:
        form.click_button(form.click_meaning)
        form.input_in_field(form.unic_n, number)
        form.input_in_field(form.named_n, name)
        form.click_button(form.confirm_add)
        form.get_element(form.confirm_add, wait_type="invisibility")
        form.wait_for_choice(number, name)

    save_field(form)
    settings.get_element(settings.custom_field_cell(russian_name), wait_type="visible")
    return russian_name, latin_name


def edit_field(settings, form, source, role, field_type, *, optional=False):
    russian_name, latin_name = source
    settings.edit_custom_field(russian_name)
    form.assert_element_text(form.add_en, reference_value=latin_name, wait_type="visible")
    updated_name = f"{russian_name} новое"
    form.backspace_and_input(form.add_ru, updated_name)
    form.backspace_and_input(form.add_en, f"{latin_name} new")
    form.dropdown_without_input(form.add_role, role)
    form.dropdown_without_input(form.add_type, field_type)
    if optional:
        form.click_button({
            "name": "required_field_switch",
            "xpath": "//button[@class='ant-switch ant-switch-checked']",
        })

    save_field(form)
    settings.get_element(settings.custom_field_cell(updated_name), wait_type="visible")
    settings.reload_page()
    settings.get_element(settings.custom_field_cell(updated_name), wait_type="visible")


def delete_field(settings, form, role, field_type):
    name, _ = create_field(settings, form, role, field_type)
    settings.delete_custom_field(name)
    settings.reload_page()
    settings.get_element(settings.add_field, wait_type="visible")
    settings.get_element(settings.custom_field_cell(name), wait_type="invisibility")


@allure.story("Extended path test")
@allure.feature("Кастомные поля")
@allure.description("ЛКП. Создание поля Заявка")
@pytest.mark.order(1)
@pytest.mark.parametrize("base_fixture", ["lkp"], indirect=True)
def test_create_custom_field_lkp(base_fixture, custom_fields, domain):
    settings, form = custom_fields
    name, _ = create_field(
        settings, form, "Заявка", "Выбор из нескольких значений",
        choices=(("24-001", "1323"), ("25-002", "1324")),
    )
    settings.reload_page()
    settings.get_element(settings.custom_field_cell(name), wait_type="visible")


@allure.story("Extended path test")
@allure.feature("Кастомные поля")
@allure.description("ЛКП. Редактирование поля Заявка на Договор")
@pytest.mark.order(2)
@pytest.mark.parametrize("base_fixture", ["lkp"], indirect=True)
def test_edit_custom_field_lkp(base_fixture, custom_fields, domain):
    settings, form = custom_fields
    source = create_field(
        settings, form, "Заявка", "Выбор из нескольких значений",
        choices=(("24-001", "1323"), ("25-002", "1324")),
    )
    edit_field(settings, form, source, "Договор", "Текстовое значение")


@allure.story("Extended path test")
@allure.feature("Кастомные поля")
@allure.description("ЛКП. Удаление поля Договор")
@pytest.mark.order(3)
@pytest.mark.parametrize("base_fixture", ["lkp"], indirect=True)
def test_delete_custom_field_lkp(base_fixture, custom_fields, domain):
    delete_field(*custom_fields, "Договор", "Текстовое значение")


@allure.story("Extended path test")
@allure.feature("Кастомные поля")
@allure.description("ЛКП. Создание поля Договор")
@pytest.mark.order(4)
@pytest.mark.parametrize("base_fixture", ["lkp"], indirect=True)
def test_create_custom_field2_lkp(base_fixture, custom_fields, domain):
    settings, form = custom_fields
    name, _ = create_field(settings, form, "Договор", "Текстовое значение")
    settings.reload_page()
    settings.get_element(settings.custom_field_cell(name), wait_type="visible")


@allure.story("Extended path test")
@allure.feature("Кастомные поля")
@allure.description("ЛКП. Редактирование поля Договор на Контрагент")
@pytest.mark.order(5)
@pytest.mark.parametrize("base_fixture", ["lkp"], indirect=True)
def test_edit_custom_field2_lkp(base_fixture, custom_fields, domain):
    settings, form = custom_fields
    source = create_field(settings, form, "Договор", "Текстовое значение")
    edit_field(settings, form, source, "Контрагент", "Числовое значение", optional=True)


@allure.story("Extended path test")
@allure.feature("Кастомные поля")
@allure.description("ЛКП. Удаление поля Контрагент")
@pytest.mark.order(6)
@pytest.mark.parametrize("base_fixture", ["lkp"], indirect=True)
def test_delete_custom_field2_lkp(base_fixture, custom_fields, domain):
    delete_field(*custom_fields, "Контрагент", "Числовое значение")
