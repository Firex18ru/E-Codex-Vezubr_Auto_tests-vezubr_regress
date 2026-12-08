import allure
import pytest
from uuid import uuid4

from pages.custom_field_param_page import CustomFieldParam
from pages.setting_page import Settings


@pytest.fixture
def custom_fields(base_fixture):
    base, sidebar = base_fixture
    sidebar.move_and_click(
        move_to=sidebar.directories_hover, click_to=sidebar.settings_button, do_assert=True,
    )
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    return settings, CustomFieldParam(base.driver)


def field_names():
    suffix = uuid4().hex[:12]
    russian_suffix = suffix.translate(str.maketrans("0123456789abcdef", "абвгдежзиклмнопр"))
    return f"Автотест {russian_suffix}", f"autotest {suffix}"


def fill_field(form, names, entity, field_type):
    form.backspace_and_input(form.add_ru, names[0])
    form.backspace_and_input(form.add_en, names[1])
    form.dropdown_without_input(form.add_role, entity)
    form.dropdown_without_input(form.add_type, field_type)


def save_and_check_field(settings, form, name):
    form.click_button(form.click_save)
    form.click_button(form.click_ok)
    form.get_element(form.click_ok, wait_type="invisibility")
    settings.get_element(settings.custom_field_cell(name), wait_type="visible")
    settings.reload_page()
    settings.get_element(settings.custom_field_cell(name), wait_type="visible")


def add_choices(form, choices):
    for number, name in choices:
        form.click_button(form.click_meaning)
        form.input_in_field(form.unic_n, number)
        form.input_in_field(form.named_n, name)
        form.click_button(form.confirm_add)
        form.get_element(form.confirm_add, wait_type="invisibility")
        form.wait_for_choice(number, name)


def delete_and_check_field(settings, name):
    settings.delete_custom_field(name)
    settings.reload_page()
    settings.get_element(settings.add_field, wait_type="visible")
    settings.get_element(settings.custom_field_cell(name), wait_type="invisibility")


@allure.story("Extended test")
@allure.feature("Кастомные поля")
@allure.description("ЛКЗ. Тест №1 Редактирование кастомных полей")
@pytest.mark.order(1)
@pytest.mark.parametrize("base_fixture", ["lkz"], indirect=True)
def test_one_custom_settings_lkz(base_fixture, custom_fields, domain):
    settings, form = custom_fields
    source = field_names()
    settings.click_button(settings.add_field)
    fill_field(form, source, "Контрагент", "Текстовое значение")
    save_and_check_field(settings, form, source[0])

    updated = (f"{source[0]} новое", f"{source[1]} new")
    settings.edit_custom_field(source[0])
    fill_field(form, updated, "Рейс", "Выбор из нескольких значений")
    add_choices(form, (("0041", "Z24-0679"), ("0042", "Z24-0680"), ("0043", "Z24-0685")))

    choice_row = "//tr[td[normalize-space(.)='0042']]"
    form.click_button({
        "name": "edit_choice",
        "xpath": f"{choice_row}//button[contains(@class,'margin-right-8')]",
    })
    form.backspace_and_input(form.named_n, "88")
    form.click_button(form.confirm_add)
    form.get_element(form.confirm_add, wait_type="invisibility")
    form.wait_for_choice("0042", "88")
    form.click_button({
        "name": "delete_choice",
        "xpath": f"{choice_row}//button[not(contains(@class,'margin-right-8'))]",
    })
    form.get_element({"name": "deleted_choice", "xpath": choice_row}, wait_type="invisibility")
    form.wait_for_choice("0041", "Z24-0679")
    form.wait_for_choice("0043", "Z24-0685")
    save_and_check_field(settings, form, updated[0])

    settings._click_custom_field_action(updated[0], "trashBinBlack")
    cancel_delete = {
        "name": "cancel_custom_field_delete",
        "xpath": settings.confirm_custom_field_delete["xpath"].replace(
            "normalize-space(.)='Да'", "normalize-space(.)='Нет'",
        ),
    }
    settings.click_button(cancel_delete)
    settings.get_element(cancel_delete, wait_type="invisibility")
    settings.get_element(settings.custom_field_cell(updated[0]), wait_type="visible")
    delete_and_check_field(settings, updated[0])


@allure.story("Extended test")
@allure.feature("Кастомные поля")
@allure.description("ЛКЗ. Тест №2 Редактирование кастомных полей")
@pytest.mark.order(2)
@pytest.mark.parametrize("base_fixture", ["lkz"], indirect=True)
def test_two_custom_settings_lkz(base_fixture, custom_fields, domain):
    settings, form = custom_fields
    source = field_names()
    settings.click_button(settings.add_field)
    fill_field(form, source, "Рейс", "Выбор из нескольких значений")
    add_choices(form, (("0037", "Z25-0128"), ("0038", "Z25-0421"), ("0039", "Z25-056")))
    save_and_check_field(settings, form, source[0])

    updated = (f"{source[0]} новое", f"{source[1]} new")
    settings.edit_custom_field(source[0])
    fill_field(form, updated, "Договор", "Числовое значение")
    save_and_check_field(settings, form, updated[0])
    delete_and_check_field(settings, updated[0])
