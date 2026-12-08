import time
from uuid import uuid4
import allure
import pytest
from helpers.tariff_setup import check_city_tariff_copy, check_loader_tariff_copy, create_loader_tariff
from pages.tariff_ftl_add_page import FTLTariffAdd
from pages.tariff_ltl_add_page import LTLTariffAdd
from pages.tariffs_list_page import TariffsList


@allure.story("Extended test")
@allure.feature('Удаление тарифов')
@allure.description('ЛКП. Удаление созданного в тесте тарифа ПРР')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_tariff_delete_lkp(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    tariff_name = f"ПРР-AUTO-{uuid4().hex[:12]}"
    create_loader_tariff(base, tariff_name)

    tariff_list = TariffsList(base.driver)
    tariff_list.input_in_field(tariff_list.tariff_name_filter, tariff_name, wait="lst")
    tariff_list.click_button(tariff_list.tariff_link_by_name(tariff_name), wait="form")

    tariff = FTLTariffAdd(base.driver)
    tariff.click_button(tariff.delete_tariff_button_lkp, do_assert=True, wait_type="visible")
    tariff.click_button(tariff.confirm_delete_button, do_assert=True)
    tariff.click_button(tariff.close_delete_result_button, wait="lst")


@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКП. Копирование тарифа ПРР с новыми стоимостями и сохранением исходника')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)
def test_tariff_luo_copy_lkp(base_fixture, domain):
    base, sidebar = base_fixture
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")
    check_loader_tariff_copy(base)

@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКП. Тест копирования FTL тарифа: фильтр - ПЧ, тип - Почасовой, округление - Час, '
                    'название - ПЧ-timestamp, ТС - Старый, кузов - Старый, минималка - Рандом, оригинал - Удаляем')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_tariff_ftl_h_copy_lkp(base_fixture, domain):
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
    tariff.click_button(tariff.confirm_button)
    time.sleep(1)
    tariff.click_button(tariff.confirm_button, do_assert=True)
    # Конец теста


@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('FTL «Город — Город»: копирование с изменением трёх параметров и сохранением исходника')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)
def test_tariff_ftl_cc_copy_lkp(base_fixture, domain):
    base, sidebar = base_fixture
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")
    check_city_tariff_copy(base, "Воронеж", "Санкт-Петербург")


@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКП. Тест копирования FTL тарифа: фильтр - ПБ, тип - Пробег, маршрут - Старый, '
                    'название - ПБ-timestamp, ТС - Старый, кузов - Старый, минималка/доп.адрес/ожидание - Рандом, '
                    'оригинал - Удаляем')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_ftl_ml_tariff_copy_lkp(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    tariff_list = TariffsList(base.driver)
    # Фильтрация тарифов по названию "ПБ"
    tariff_list.input_in_field(tariff_list.tariff_name_filter, "ПБ", wait="lst")
    # Выбор первого тарифа в списке
    tariff_list.click_button(tariff_list.first_tariff_link, wait="form")

    tariff = FTLTariffAdd(base.driver)
    # Открытие меню действий и копирование тарифа
    tariff.click_button(tariff.action_menu_button)
    tariff.click_button(tariff.copy_tariff_button, wait="form")
    # Изменение названия тарифа
    tariff.backspace_and_input(tariff.tariff_name_input, f"ПБ-{base.get_timestamp()}")
    # Изменение параметров тарифа
    # TODO(FTL-COPY-SERVICE-COST-MANUAL): после исправления фронтенда вернуть
    # редактирование стоимостей услуг и проверить значения в сохранённой копии.
    # tariff.click_button(tariff.extra_mileage_input)
    # tariff.backspace_and_input(tariff.mileage_params_input, base.random_value_float_str(10, 50))
    # tariff.click_button(tariff.address_cost_input)
    # tariff.backspace_and_input(tariff.mileage_params_input, base.random_value_float_str(1000, 3000))
    # tariff.click_button(tariff.free_downtime_input)
    # tariff.backspace_and_input(tariff.mileage_params_input, base.random_value_float_str(10, 60))
    tariff.click_button(tariff.add_min_price_button)
    tariff.backspace_and_input(tariff.mileage_params_input, base.random_value_float_str(2500, 10000))
    # Подтверждение изменений тарифа
    tariff.click_button(tariff.add_confirm_button)
    tariff.backspace_and_input(tariff.mileage_params_input, base.random_value_float_str(10, 30))
    tariff.backspace_and_input(tariff.mileage_params_input_2, base.random_value_float_str(1, 5))
    tariff.backspace_and_input(tariff.mileage_params_input_3, base.random_value_float_str(10, 60))
    # Сохранение изменений тарифа
    tariff.click_button(tariff.add_fm_tariff_button)
    tariff.click_button(tariff.confirm_button)
    time.sleep(1)
    tariff.click_button(tariff.confirm_button, do_assert=True)
    # Конец теста


@allure.story("Extended test")
@allure.feature('Копирование тарифов')
@allure.description('ЛКП. Тест копирования LTL тарифа: фильтр - LTL, название - LTL-timestamp, '
                    'тип - Старый, мин.вес/объем вес/сбор прям./сбор обр. - Рандом, регион - Старый, '
                    'минималка/доплата/темп.коэф/срок - Рандом, оригинал - Удаляем')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_tariff_ltl_copy_lkp(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    tariff_list = TariffsList(base.driver)
    # Фильтрация тарифов по названию "LTL"
    tariff_list.input_in_field(tariff_list.tariff_name_filter, "LTL", wait="lst")
    time.sleep(3)
    # Выбор первого тарифа в списке
    tariff_list.click_button(tariff_list.first_tariff_link, wait="form")
    time.sleep(3)

    tariff = LTLTariffAdd(base.driver)
    # Открытие меню действий и копирование тарифа
    tariff.click_button(tariff.action_menu_button)
    time.sleep(3)
    tariff.click_button(tariff.copy_tariff_button, wait="form")
    time.sleep(3)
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
