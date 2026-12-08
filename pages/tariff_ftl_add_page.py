from selenium.webdriver.common.keys import Keys

from base.base_class import Base


class FTLTariffAdd(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    """Tariffs types drop-down list"""
    tariff_type_select = {
        "xpath": "(//div[@class='ant-select-selection__rendered'])[1]",
        "name": "tariff_type_select"
    }
    """Ftl types drop-down list"""
    ftl_type_select = {
        "xpath": "(//div[@class='ant-select-selection__rendered'])[2]",
        "name": "ftl_type_select"
    }
    """Fixed types drop-down list"""
    fixed_type_select = {
        "xpath": "(//div[@class='ant-select-selection__rendered'])[4]",
        "name": "fixed_type_select"
    }
    # departures_city_input = {
    #     "xpath": "(//input[@class='ant-input ant-select-search__field'])[1]",
    #     "name": "departures_city_input"
    # }
    departures_city_input = {
        "xpath": "//input[@class='ant-input ant-select-search__field']",
        "name": "departures_city_input"
    }
    # arrival_city_input = {
    #     "xpath": "(//input[@class='ant-input ant-select-search__field'])[2]",
    #     "name": "arrival_city_input"
    # }
    arrival_city_input = {
        "xpath": "//div[@class='tariffs page-tariffs-add page-tariffs-add path-tariffs-add container']//div[2]//label[1]//div[1]//div[1]//div[1]//div[1]//div[1]//ul[1]//li[1]//div[1]//input[1]",
        "name": "arrival_city_input"
    }
    select_city_one = {
        "xpath": "//li[contains(text(),'г Мурманск')]",
        "name": "select_city_one"
    }
    select_city_two = {
        "xpath": "//li[@class='ant-select-dropdown-menu-item ant-select-dropdown-menu-item-active']",
        "name": "select_city_two"
    }
    select_city_three = {
        "xpath": "//li[contains(text(),'г Екатеринбург')]",
        "name": "select_city_three"
    }
    select_city_four = {
        "xpath": "//li[contains(text(),'г Воронеж')]",
        "name": "select_city_three"
    }
    tariff_name_input = {
        "xpath": "//input[@placeholder='Название тарифа']",
        "name": "tariff_name_input"
    }
    """Vehicle types drop-down list"""
    vehicle_type_select = {
        "xpath": "(//div[@title='Добавить машину'])[2]",
        "name": "vehicle_type_select"
    }
    body_type_closed_checkbox = {
        "xpath": "//span[@class='ant-checkbox']",
        "name": "body_type_closed_checkbox"
    }
    price_input = {
        "xpath": "//div[@class='tariff-cost-wrap tariff-cost-wrap--editable']",
        "name": "price_input"
    }
    address_cost_input = {
        "xpath": "(//div[@class='tariff-cost-wrap tariff-cost-wrap--editable'])[1]",
        "name": "address_cost_input"
    }
    free_downtime_input = {
        "xpath": "(//div[@class='tariff-cost-wrap tariff-cost-wrap--editable'])[2]",
        "name": "free_downtime_input"
    }
    extra_mileage_input = {
        "xpath": "//div[@class='tariff-cost-wrap tariff-cost-wrap--editable']",
        "name": "extra_mileage_input"
    }
    hourly_params_input = {
        "xpath": "//input[@role='spinbutton']",
        "name": "hourly_params_input"
    }
    fixed_params_input = {
        "xpath": "(//input[@role='spinbutton'])[2]",
        "name": "fixed_params_input"
    }
    mileage_params_input = {
        "xpath": "(//input[@role='spinbutton'])",
        "name": "mileage_params_input"
    }
    mileage_params_input_2 = {
        "xpath": "(//input[@role='spinbutton'])[2]",
        "name": "mileage_params_input"
    }
    mileage_params_input_3 = {
        "xpath": "(//input[@role='spinbutton'])[3]",
        "name": "mileage_params_input"
    }
    add_hourly_tariff_button = {
        "xpath": "//button[@class='semi-wide margin-left-16 element-button theme-primary']",
        "name": "add_hourly_tariff_button",
        "reference_xpath": "//div[@class='ant-modal-confirm-content' and text()='Тариф был успешно создан']",
        "reference": "Тариф был успешно создан"
    }
    add_fm_tariff_button = {
        "xpath": "//button[@class='ant-btn semi-wide margin-left-16 ant-btn-primary']",
        "name": "add_fm_tariff_button",
        "reference_xpath": "//div[@class='ant-modal-confirm-content' and text()='Тариф был успешно создан']",
        "reference": "Тариф был успешно создан"
    }
    confirm_button = {
        "xpath": "//button[@class='ant-btn ant-btn-primary' and span[normalize-space(.)='OK' or normalize-space(.)='Да']]",
        "name": "confirm_button",
        "reference": "OK"
    }
    """First address drop-down list"""
    first_address_select = {
        "xpath": "//*[@id='tariff-address-0']",
        "name": "first_address_select"
    }
    select_first_radio = {
        "xpath": "//span[@class='ant-radio']",
        "name": "select_first_radio"
    }
    """Second address drop-down list"""
    second_address_select = {
        "xpath": "//*[@id='tariff-address-1']",
        "name": "second_address_select"
    }
    select_second_radio = {
        "xpath": "(//span[@class='ant-radio'])[2]",
        "name": "select_second_radio"
    }
    confirm_address_button = {
        "xpath": "//button[@class='ant-btn ant-btn-primary' and span[contains(text(), 'Применить выбранный')]]",
        "name": "confirm_address_button"
    }
    add_min_price_button = {
        "xpath": "//i[@title='Фильтр']",
        "name": "add_min_price_button"
    }
    add_confirm_button = {
        "xpath": "//button[@class='ant-btn ant-btn-primary ant-btn-sm']",
        "name": "add_min_price_button"
    }
    # delete_tariff_button = {
    #     "xpath": "//button[contains(., 'Удалить')]",
    #     "name": "delete_tariff_button",
    #     "reference_xpath": "//div[@class='ant-modal-confirm-content' and text()='Тариф успешно удален']",
    #     "reference": "Тариф успешно удален"
    # }
    delete_tariff_button_lkz = {
        "xpath": "//button[@class='ant-btn semi-wide margin-left-16 ant-btn-primary']",
        "name": "delete_tariff_button_lkz",
        "reference_xpath": "//span[@class='ant-modal-confirm-title']",
        "reference": "Подтвердите действие"
    }
    delete_tariff_button_lke = {
        "xpath": "//button[contains(text(),'Удалить')]",
        "name": "delete_tariff_button_lke",
        "reference_xpath": "//span[@class='ant-modal-confirm-title']",
        "reference": "Подтвердите действие"
    }
    delete_tariff_button_lkp = {
        "xpath": "//button[contains(text(),'Удалить')]",
        "name": "delete_tariff_button_lkp",
        "reference_xpath": "//span[@class='ant-modal-confirm-title']",
        "reference": "Подтвердите действие"
    }

    confirm_delete_button = {
        "xpath": "//div[contains(@class,'ant-modal-confirm') and .//span["
                 "@class='ant-modal-confirm-title' and normalize-space(.)='Подтвердите действие']]"
                 "//button[span[normalize-space(.)='Да']]",
        "name": "confirm_delete_button",
        "reference_xpath": "//div[@class='ant-modal-confirm-content' and "
                           "normalize-space(.)='Тариф успешно удален']",
        "reference": "Тариф успешно удален"
    }
    close_delete_result_button = {
        "xpath": "//div[contains(@class,'ant-modal-confirm') and .//div["
                 "@class='ant-modal-confirm-content' and normalize-space(.)='Тариф успешно удален']]"
                 "//button[span[normalize-space(.)='OK']]",
        "name": "close_delete_result_button"
    }
    clone_tariff_button = {
        "xpath": "//button[contains(., 'Клонировать')]",
        "name": "clone_tariff_button"
    }
    action_menu_button = {
        "xpath": "//button[@class='filter-button circle default']",
        "name": "action_menu_button"
    }
    copy_tariff_button = {
        "xpath": "//span[contains(., 'Копировать тариф')]",
        "name": "copy_tariff_button"
    }

    keep_source_button = {
        "xpath": "//div[@class='ant-modal-confirm-body-wrapper']"
                 "[.//div[@class='ant-modal-confirm-content' and normalize-space(.)='Хотите удалить исходный тариф?']]"
                 "//button[span[normalize-space(.)='Нет']]",
        "name": "keep_ftl_source_button",
        "reference_xpath": "//div[@class='ant-modal-confirm-body-wrapper']"
                           "[.//div[@class='ant-modal-confirm-content' and normalize-space(.)='Хотите удалить исходный тариф?']]"
                           "//span[@class='ant-modal-confirm-title']",
        "reference": "Тариф был успешно создан",
    }
    fixed_copy_result = {
        "xpath": "//div[@class='ant-modal-confirm-body-wrapper']"
                 "[.//div[@class='ant-modal-confirm-content' and normalize-space(.)='Хотите удалить исходный тариф?']"
                 " or .//span[@class='ant-modal-confirm-title' and normalize-space(.)='Ошибка']]",
        "name": "fixed_copy_result",
    }

    def fixed_tariff_cell(self, vehicle, column):
        return {
            "xpath": f"//tr[td[1][normalize-space(.)='{vehicle}']]/td[{column}]",
            "name": f"fixed_tariff_column_{column}",
        }

    def set_fixed_tariff_value(self, vehicle, column, value):
        cell = self.fixed_tariff_cell(vehicle, column)
        self.click_button({
            "xpath": cell["xpath"] + "//div[contains(@class,'tariff-cost-wrap--editable')]",
            "name": cell["name"],
        })
        editor = self.get_element({
            "xpath": cell["xpath"] + "//input[@role='spinbutton']",
            "name": cell["name"] + "_editor",
        })["element"]
        editor.send_keys(Keys.CONTROL, "a", Keys.NULL)
        editor.send_keys(str(value))
        entered_value = editor.get_property("value")
        assert entered_value == str(value), f"Ожидалось {value}, введено {entered_value}"
        editor.send_keys(Keys.ENTER)

    def set_mileage_service_cost(self, vehicle, column, value):
        cell = self.fixed_tariff_cell(vehicle, column)
        self.click_button({
            "xpath": cell["xpath"] + "//div[contains(@class,'tariff-cost-wrap--editable')]",
            "name": cell["name"],
        })
        input_locator = {
            "xpath": cell["xpath"] + "//input[@role='spinbutton']",
            "name": cell["name"] + "_editor",
        }
        editor = self.get_element(input_locator)["element"]
        editor.click()
        editor.send_keys(Keys.CONTROL, "a", Keys.NULL)
        editor.send_keys(str(value))
        entered = editor.get_property("value")
        assert entered == str(value), f"Столбец {column}: введено {entered}, ожидалось {value}"
        self.click_button(self.tariff_name_input)
        self.get_element(input_locator, wait_type="invisibility")
        displayed = self.get_element(cell, wait_type="visible")["element"].text.strip()
        print(f"Цена в столбце {column}: введено {entered}, после клика вне поля в сетке {displayed}")
        return displayed
