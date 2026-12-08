from uuid import uuid4

from pages.tariff_ftl_add_page import FTLTariffAdd
from pages.tariff_luo_add_page import LUOTariffAdd
from pages.tariffs_list_page import TariffsList


def create_hourly_tariff(base, tariff_name):
    tariff_list = TariffsList(base.driver)
    # Клик по кнопке добавления нового тарифа
    tariff_list.click_button(tariff_list.add_tariff_button)

    add_tariff = FTLTariffAdd(base.driver)
    # Выбор типа тарифа "FTL"
    add_tariff.dropdown_without_input(add_tariff.tariff_type_select, "FTL")
    # Выбор подтипа тарифа "Почасовой"
    add_tariff.dropdown_without_input(add_tariff.ftl_type_select, "Почасовой")
    # Ввод названия тарифа
    add_tariff.input_in_field(add_tariff.tariff_name_input, tariff_name)
    # Выбор типа ТС "до 0.5т"
    add_tariff.dropdown_without_input(add_tariff.vehicle_type_select, "до 0.5т")
    # Установка флага "Закрытый кузов"
    add_tariff.click_button(add_tariff.body_type_closed_checkbox)
    # Ввод минимальной стоимости
    add_tariff.click_button(add_tariff.price_input)
    add_tariff.input_in_field(add_tariff.hourly_params_input, base.random_value_float_str(3000, 5000))
    # Подтверждение и сохранение тарифа
    add_tariff.click_button(add_tariff.add_hourly_tariff_button, do_assert=True)
    add_tariff.click_button(add_tariff.confirm_button, wait="lst")


def create_loader_tariff(base, tariff_name):
    tariff_list = TariffsList(base.driver)
    # Клик по кнопке добавления нового тарифа
    tariff_list.click_button(tariff_list.add_tariff_button)

    add_tariff = LUOTariffAdd(base.driver)
    # Выбор типа тарифа "ПРР"
    add_tariff.dropdown_without_input(add_tariff.tariff_type_select, "ПРР")
    # Ввод названия тарифа
    add_tariff.input_in_field(add_tariff.tariff_name_input, tariff_name)
    # Выбор типа специалиста "Грузчик"
    add_tariff.dropdown_without_input(add_tariff.loader_type_select, "Грузчик")
    # Ввод минимальной стоимости тарифа
    add_tariff.click_button(add_tariff.price_input)
    add_tariff.input_in_field(add_tariff.params_input, base.random_value_float_str(2500, 4000))
    # Ввод стоимости за час
    add_tariff.click_button(add_tariff.price_hour_input)
    add_tariff.input_in_field(add_tariff.params_input, base.random_value_float_str(500, 1000))
    # Ввод стоимости за МКАД
    add_tariff.click_button(add_tariff.price_mrr_input)
    add_tariff.input_in_field(add_tariff.params_input, base.random_value_float_str(100, 500))
    # Подтверждение и сохранение тарифа
    add_tariff.click_button(add_tariff.add_tariff_button, do_assert=True)
    add_tariff.click_button(add_tariff.confirm_add_button, wait="lst")


def check_loader_tariff_copy(base):
    source_name = f"ПРР-AUTO-{uuid4().hex[:12]}"
    copy_name = f"{source_name}-copy"
    create_loader_tariff(base, source_name)

    tariff_list = TariffsList(base.driver)
    tariff_list.input_in_field(tariff_list.tariff_name_filter, source_name, wait="lst")
    source_link = tariff_list.tariff_link_by_name(source_name)
    source_url = tariff_list.get_element(source_link)["element"].get_attribute("href")
    tariff_list.click_button(source_link, wait="form")

    tariff = LUOTariffAdd(base.driver)
    tariff.click_button(tariff.action_menu_button)
    tariff.click_button(tariff.copy_tariff_button, wait="form")
    tariff.backspace_and_input(tariff.tariff_name_input, copy_name)
    costs = (base.random_value_int(2500, 4000), base.random_value_int(500, 1000),
             base.random_value_int(100, 500))
    for column, value in enumerate(costs, start=2):
        tariff.set_loader_cost(column, value)
    tariff.click_button(tariff.add_tariff_button)
    tariff.assert_element_text(tariff.keep_source_button, wait_type="visible")
    tariff.click_button(tariff.keep_source_button, wait="lst")

    tariff_list.input_in_field(tariff_list.tariff_name_filter, source_name, wait="lst")
    saved_source = tariff_list.get_element(source_link)["element"]
    saved_copy = tariff_list.get_element(tariff_list.tariff_link_by_name(copy_name))["element"]
    assert saved_source.get_attribute("href") == source_url
    copy_url = saved_copy.get_attribute("href")
    assert copy_url and copy_url != source_url
    print(f"Исходный тариф: {source_url}; копия: {copy_url}")
    tariff_list.click_button(tariff_list.tariff_link_by_name(copy_name), wait="form")
    for column, value in enumerate(costs, start=2):
        tariff.assert_element_text(tariff.loader_cost_cell(column), str(value), wait_type="visible")


def create_mileage_tariff(base, tariff_name, *, price=None):
    tariff_list = TariffsList(base.driver)
    # Клик по кнопке добавления нового тарифа
    tariff_list.click_button(tariff_list.add_tariff_button)

    add_tariff = FTLTariffAdd(base.driver)
    # Выбор типа тарифа "FTL"
    add_tariff.dropdown_without_input(add_tariff.tariff_type_select, "FTL")
    # Выбор подтипа тарифа "Пробег"
    add_tariff.dropdown_without_input(add_tariff.ftl_type_select, "Пробег")
    # Ввод названия тарифа
    add_tariff.input_in_field(add_tariff.tariff_name_input, tariff_name)
    # Выбор типа ТС "5т / 36м3 / 15пал."
    vehicle = "5т / 36м3 / 15пал."
    add_tariff.dropdown_without_input(add_tariff.vehicle_type_select, vehicle)
    # Установка флага "Закрытый кузов"
    add_tariff.click_button(add_tariff.body_type_closed_checkbox)
    if price is None:
        for field, bounds in (
            (add_tariff.extra_mileage_input, (10, 50)),
            (add_tariff.address_cost_input, (1000, 3000)),
            (add_tariff.free_downtime_input, (10, 60)),
        ):
            add_tariff.click_button(field)
            add_tariff.input_in_field(add_tariff.mileage_params_input, base.random_value_float_str(*bounds))
    else:
        for column in (3, 4, 5):
            assert add_tariff.set_mileage_service_cost(vehicle, column, price) == str(price)
    # Ввод минимальной стоимости
    add_tariff.click_button(add_tariff.add_min_price_button)
    minimum = base.random_value_float_str(2500, 10000) if price is None else str(price)
    add_tariff.input_in_field(add_tariff.mileage_params_input, minimum)
    # Подтверждение изменений тарифа
    add_tariff.click_button(add_tariff.add_confirm_button)
    add_tariff.input_in_field(add_tariff.mileage_params_input, base.random_value_float_str(10, 30))
    add_tariff.input_in_field(add_tariff.mileage_params_input_2, base.random_value_float_str(1, 5))
    add_tariff.input_in_field(add_tariff.mileage_params_input_3, base.random_value_float_str(10, 60))
    # Сохранение изменений тарифа
    add_tariff.click_button(add_tariff.add_fm_tariff_button, do_assert=True)
    add_tariff.click_button(add_tariff.confirm_button, wait="lst")


def check_city_tariff_copy(base, departure, arrival):
    source_name = f"ГГ-AUTO-{uuid4().hex[:12]}"
    copy_name = f"{source_name}-copy"
    vehicle = "1.5т / 9м3 / 4пал."
    tariff_list = TariffsList(base.driver)
    tariff = FTLTariffAdd(base.driver)

    tariff_list.click_button(tariff_list.add_tariff_button)
    tariff.dropdown_without_input(tariff.tariff_type_select, "FTL")
    tariff.dropdown_without_input(tariff.ftl_type_select, "Фиксированный")
    tariff.input_in_field(tariff.tariff_name_input, source_name)
    tariff.dropdown_without_input(tariff.fixed_type_select, "Нас. пункт - Нас. пункт")
    for field, city, query in (
        (tariff.departures_city_input, departure, f"г {departure}"),
        (tariff.arrival_city_input, arrival, arrival),
    ):
        tariff.input_in_field(field, query)
        tariff.click_button({
            "xpath": "//div[contains(@class,'ant-select-dropdown') and "
                     "not(contains(@class,'ant-select-dropdown-hidden'))]"
                     f"//li[@role='option' and (normalize-space(.)='{city}' or contains(., 'г {city}'))]",
            "name": f"city_option_{city}",
        })
    tariff.dropdown_without_input(tariff.vehicle_type_select, vehicle)
    tariff.click_button(tariff.body_type_closed_checkbox)
    for column, value in enumerate((6100, 1300, 20), start=3):
        tariff.set_fixed_tariff_value(vehicle, column, value)
    tariff.click_button(tariff.add_fm_tariff_button, do_assert=True)
    tariff.click_button(tariff.confirm_button, wait="lst")

    source_link = tariff_list.tariff_link_by_name(source_name)
    tariff_list.input_in_field(tariff_list.tariff_name_filter, source_name, wait="lst")
    source_url = tariff_list.get_element(source_link)["element"].get_attribute("href")
    tariff_list.click_button(source_link, wait="form")
    tariff.click_button(tariff.action_menu_button)
    tariff.click_button(tariff.copy_tariff_button, wait="form")
    tariff.backspace_and_input(tariff.tariff_name_input, copy_name)
    copy_values = (7600, 1800, 35)
    for column, value in enumerate(copy_values, start=3):
        tariff.set_fixed_tariff_value(vehicle, column, value)
    tariff.click_button(tariff.add_fm_tariff_button)
    result = tariff.get_element(tariff.fixed_copy_result, wait_type="visible")["element"]
    assert "Хотите удалить исходный тариф?" in result.text, result.text
    tariff.assert_element_text(tariff.keep_source_button, wait_type="visible")
    tariff.click_button(tariff.keep_source_button, wait="lst")

    copy_link = tariff_list.tariff_link_by_name(copy_name)
    tariff_list.input_in_field(tariff_list.tariff_name_filter, source_name, wait="lst")
    assert tariff_list.get_element(source_link)["element"].get_attribute("href") == source_url
    copy_url = tariff_list.get_element(copy_link)["element"].get_attribute("href")
    assert copy_url and copy_url != source_url
    print(f"Исходный тариф: {source_url}; копия: {copy_url}")
    tariff_list.click_button(copy_link, wait="form")
    for column, value in enumerate(copy_values, start=3):
        tariff.assert_element_text(tariff.fixed_tariff_cell(vehicle, column), str(value), wait_type="visible")
