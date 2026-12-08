import time
from uuid import uuid4
import allure
import pytest
from helpers.tariff_setup import check_loader_tariff_copy, create_hourly_tariff, create_mileage_tariff
from pages.tariff_ftl_add_page import FTLTariffAdd
from pages.tariff_ltl_add_page import LTLTariffAdd
from pages.tariffs_list_page import TariffsList


@allure.story("Extended test")
@allure.feature('Удаление тарифов')
@allure.description('ЛКЭ. Удаление созданного в тесте тарифа ПЧ')
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_tariff_delete_lke(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    tariff_name = f"ПЧ-AUTO-{uuid4().hex[:12]}"
    create_hourly_tariff(base, tariff_name)

    tariff_list = TariffsList(base.driver)
    tariff_list.input_in_field(tariff_list.tariff_name_filter, tariff_name, wait="lst")
    tariff_list.click_button(tariff_list.tariff_link_by_name(tariff_name), wait="form")

    tariff = FTLTariffAdd(base.driver)
    tariff.click_button(tariff.delete_tariff_button_lke, do_assert=True, wait_type="visible")
    tariff.click_button(tariff.confirm_delete_button, do_assert=True)
    tariff.click_button(tariff.close_delete_result_button, wait="lst")


@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКЭ. Копирование тарифа ПРР с новыми стоимостями и сохранением исходника')
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)
def test_tariff_luo_copy_lke(base_fixture, domain):
    base, sidebar = base_fixture
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")
    check_loader_tariff_copy(base)

@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКЭ. Тест копирования FTL тарифа: фильтр - ПЧ, тип - Почасовой, округление - Час, '
                    'название - ПЧ-timestamp, ТС - Старый, кузов - Старый, минималка - Рандом, оригинал - Удаляем')
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_tariff_ftl_h_copy_lke(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    tariff_list = TariffsList(base.driver)
    # Фильтрация тарифов по названию "ПЧ"
    tariff_list.input_in_field(tariff_list.tariff_name_filter, "ПЧ", wait="lst")
    # Выбор первого тарифа в списке
    tariff_list.click_button(tariff_list.first_tariff_link, wait="form")

    tariff = FTLTariffAdd(base.driver)
    # Открытие меню действий и копирование тарифа
    tariff.click_button(tariff.action_menu_button)
    tariff.click_button(tariff.copy_tariff_button, wait="form")
    # Изменение названия тарифа
    tariff.backspace_and_input(tariff.tariff_name_input, f"ПЧ-{base.get_timestamp()}")
    # Изменение параметров тарифа
    tariff.click_button(tariff.price_input)
    tariff.backspace_and_input(tariff.hourly_params_input, base.random_value_float_str(3000, 5000))
    # Сохранение изменений тарифа
    tariff.click_button(tariff.add_hourly_tariff_button)
    time.sleep(5)
    tariff.click_button(tariff.confirm_button)
    time.sleep(5)
    tariff.click_button(tariff.confirm_button, do_assert=True)
    # Конец теста


@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКЭ. Тест копирования FTL тарифа: фильтр - ГГ, тип - Фиксированный, маршрут - Старый, название '
                    '- ГГ-timestamp, ТС - Старый, кузов - Старый, минималка/доп.адрес/ожидание - Рандом, '
                    'оригинал - Удаляем')
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_tariff_ftl_cc_copy_lke(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    tariff_list = TariffsList(base.driver)
    # Фильтрация тарифов по названию "ГГ"
    tariff_list.input_in_field(tariff_list.tariff_name_filter, "ГГ", wait="lst")
    # Выбор первого тарифа в списке
    tariff_list.click_button(tariff_list.first_tariff_link, wait="form")

    tariff = FTLTariffAdd(base.driver)
    # Открытие меню действий и копирование тарифа
    tariff.click_button(tariff.action_menu_button)
    tariff.click_button(tariff.copy_tariff_button, wait="form")
    # Изменение названия тарифа
    tariff.backspace_and_input(tariff.tariff_name_input, f"ГГ-{base.get_timestamp()}")
    # Изменение параметров тарифа
    tariff.click_button(tariff.price_input)
    tariff.backspace_and_input(tariff.fixed_params_input, base.random_value_float_str(5000, 10000))
    tariff.click_button(tariff.address_cost_input)
    tariff.backspace_and_input(tariff.fixed_params_input, base.random_value_float_str(1000, 3000))
    tariff.click_button(tariff.free_downtime_input)
    tariff.backspace_and_input(tariff.fixed_params_input, base.random_value_float_str(10, 60))
    # Сохранение изменений тарифа
    tariff.click_button(tariff.add_fm_tariff_button)
    tariff.click_button(tariff.confirm_button)
    time.sleep(1)
    tariff.click_button(tariff.confirm_button, do_assert=True)
    # Конец теста


@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКЭ. Копирование FTL-тарифа «Пробег» с изменением параметров и сохранением исходника')
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_ftl_ml_tariff_copy_lke(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    source_name = f"ПБ-AUTO-{uuid4().hex[:12]}"
    copy_name = f"{source_name}-copy"
    vehicle = "5т / 36м3 / 15пал."
    create_mileage_tariff(base, source_name, price=100)

    tariff_list = TariffsList(base.driver)
    source_link = tariff_list.tariff_link_by_name(source_name)
    tariff_list.input_in_field(tariff_list.tariff_name_filter, source_name, wait="lst")
    source_url = tariff_list.get_element(source_link)["element"].get_attribute("href")
    tariff_list.click_button(source_link, wait="form")

    tariff = FTLTariffAdd(base.driver)
    # Открытие меню действий и копирование тарифа
    tariff.click_button(tariff.action_menu_button)
    tariff.click_button(tariff.copy_tariff_button, wait="form")
    # Изменение названия тарифа
    tariff.backspace_and_input(tariff.tariff_name_input, copy_name)
    # Дополнительный пробег, дополнительный адрес и простой на адресах
    columns = (3, 4, 5)
    copy_price = 200
    displayed_costs = [tariff.set_mileage_service_cost(vehicle, column, copy_price) for column in columns]
    tariff.click_button(tariff.add_min_price_button)
    tariff.backspace_and_input(tariff.mileage_params_input, str(copy_price))
    # Подтверждение изменений тарифа
    tariff.click_button(tariff.add_confirm_button)
    tariff.backspace_and_input(tariff.mileage_params_input, base.random_value_float_str(10, 30))
    tariff.backspace_and_input(tariff.mileage_params_input_2, base.random_value_float_str(1, 5))
    tariff.backspace_and_input(tariff.mileage_params_input_3, base.random_value_float_str(10, 60))
    tariff.click_button(tariff.add_fm_tariff_button)
    result = tariff.get_element(tariff.fixed_copy_result, wait_type="visible")["element"]
    assert "Хотите удалить исходный тариф?" in result.text, f"Цены в сетке: {displayed_costs}. {result.text}"
    tariff.assert_element_text(tariff.keep_source_button, wait_type="visible")
    tariff.click_button(tariff.keep_source_button, wait="lst")

    tariff_list.input_in_field(tariff_list.tariff_name_filter, source_name, wait="lst")
    assert tariff_list.get_element(source_link)["element"].get_attribute("href") == source_url
    copy_link = tariff_list.tariff_link_by_name(copy_name)
    copy_url = tariff_list.get_element(copy_link)["element"].get_attribute("href")
    assert copy_url and copy_url != source_url
    print(f"Исходный тариф: {source_url}; копия: {copy_url}")
    tariff_list.click_button(copy_link, wait="form")
    assert displayed_costs == [str(copy_price)] * len(columns), f"Цены до сохранения: {displayed_costs}"
    for column in columns:
        cell = tariff.get_element(tariff.fixed_tariff_cell(vehicle, column), wait_type="visible")["element"]
        assert cell.text.strip() == str(copy_price), f"Столбец {column}: ожидалось {copy_price}, получено {cell.text}"


@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКЭ. Тест копирования LTL тарифа: фильтр - LTL, название - LTL-timestamp, тип - Старый, '
                    'мин.вес/объем вес/сбор прям./сбор обр. - Рандом, регион - Старый, '
                    'минималка/доплата/темп.коэф/срок - Рандом, оригинал - Удаляем')
@pytest.mark.parametrize('base_fixture', ['lke'], indirect=True)  # Параметризация роли
def test_tariff_ltl_copy_lke(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    tariff_list = TariffsList(base.driver)
    # Фильтрация тарифов по названию "LTL"
    tariff_list.input_in_field(tariff_list.tariff_name_filter, "LTL", wait="lst")
    # Выбор первого тарифа в списке
    tariff_list.click_button(tariff_list.first_tariff_link, wait="form")

    tariff = LTLTariffAdd(base.driver)
    # Открытие меню действий и копирование тарифа
    tariff.click_button(tariff.action_menu_button)
    tariff.click_button(tariff.copy_tariff_button, wait="form")
    # Изменение параметров тарифа
    tariff.backspace_and_input(tariff.min_weight_input, base.random_value_float_str(10, 100))
    tariff.backspace_and_input(tariff.volumetric_weight_input, base.random_value_float_str(10, 100))
    tariff.backspace_and_input(tariff.direct_price_input, base.random_value_float_str(100, 500))
    tariff.backspace_and_input(tariff.reverse_price_input, base.random_value_float_str(100, 500))
    tariff.backspace_and_input(tariff.min_price_input, base.random_value_float_str(1000, 3000))
    tariff.backspace_and_input(tariff.kg_price_input, base.random_value_float_str(50, 200))
    tariff.backspace_and_input(tariff.temp_coeff_input, base.random_value_float_str(1.0, 5.0))
    tariff.backspace_and_input(tariff.delivery_time_input, base.random_value_float_str(5, 50))
    # Сохранение изменений тарифа
    tariff.click_button(tariff.add_tariff_button)
    tariff.assert_element_text(tariff.keep_source_tariff_button, wait_type="visible")
    tariff.click_button(tariff.keep_source_tariff_button, wait="lst")
    # Конец теста
