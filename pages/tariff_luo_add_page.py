from selenium.webdriver.common.keys import Keys

from base.base_class import Base


class LUOTariffAdd(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    """Tariffs types drop-down list"""
    tariff_type_select = {
        "xpath": "(//div[@class='ant-select-selection__rendered'])[1]",
        "name": "tariff_type_select"
    }
    tariff_name_input = {
        "xpath": "//input[@placeholder='Название тарифа']",
        "name": "tariff_name_input"
    }
    """Loader types drop-down list"""
    loader_type_select = {
        "xpath": "(//div[@class='ant-select-selection__rendered'])[5]",
        "name": "loader_type_select"
    }
    price_input = {
        "xpath": "//div[@class='tariff-cost-wrap tariff-cost-wrap--editable']",
        "name": "price_input"
    }
    params_input = {
        "xpath": "//input[@role='spinbutton']",
        "name": "params_input"
    }
    price_hour_input = {
        "xpath": "//div[@class='tariff-cost-wrap tariff-cost-wrap--editable']",
        "name": "price_hour_input"
    }
    price_mrr_input = {
        "xpath": "(//div[@class='tariff-cost-wrap tariff-cost-wrap--editable'])[2]",
        "name": "price_mrr_input"
    }
    hourly_params_input = {
        "xpath": "//input[@role='spinbutton']",
        "name": "hourly_params_input"
    }
    add_tariff_button = {
        "xpath": "//button[@class='semi-wide margin-left-16 element-button theme-primary']",
        "name": "add_tariff_button",
        "reference_xpath": "//div[@class='ant-modal-confirm-content' and text()='Тариф был успешно создан']",
        "reference": "Тариф был успешно создан"
    }
    confirm_add_button = {
        "xpath": "//button[@class='ant-btn ant-btn-primary' and span[normalize-space(.)='OK']]",
        "name": "confirm_add_button"
    }
    keep_source_button = {
        "xpath": (
            "//div[@class='ant-modal-confirm-body-wrapper']"
            "[.//div[@class='ant-modal-confirm-content' and normalize-space(.)='Хотите удалить исходный тариф?']]"
            "//button[span[normalize-space(.)='Нет']]"
        ),
        "name": "keep_source_button",
        "reference_xpath": (
            "//div[@class='ant-modal-confirm-body-wrapper']"
            "[.//div[@class='ant-modal-confirm-content' and normalize-space(.)='Хотите удалить исходный тариф?']]"
            "//span[@class='ant-modal-confirm-title']"
        ),
        "reference": "Тариф был успешно создан"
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
    # confirm_button = {
    #     "xpath": "//button[@class='ant-btn ant-btn-primary']",
    #     "name": "confirm_button",
    #     "reference": "OK"
    # }
    confirm_button = {
        "xpath": "//button[@class='ant-btn ant-btn-primary' and span[normalize-space(.)='Да']]",
        "name": "confirm_button"
    }

    def loader_cost_cell(self, column):
        return {
            "xpath": f"//tr[td[normalize-space(.)='Грузчик']]/td[{column}]",
            "name": f"loader_cost_column_{column}",
        }

    def set_loader_cost(self, column, value):
        cell = self.loader_cost_cell(column)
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
