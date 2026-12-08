from base.base_class import Base
from selenium.webdriver.common.by import By


class Agreement(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    main_tab = {
        "xpath": "//a[contains(.,'Основное')]",
        "name": "main_tab"
    }
    extra_agreement_tab = {
        "xpath": "//a[text()='ДУ тарификации']",
        "name": "extra_agreement_tab"
    }
    additional_tab = {
        "xpath": "//a[contains(.,'Дополнительное')]",
        "name": "additional_tab"
    }
    add_extra_agr_button = {
        "xpath": "//p[@class='no-margin']",
        "name": "add_extra_agr_button"
    }
    tariff_add_later = {
        "xpath": "//button[contains(., 'Назначить позже')]",
        "name": "tariff_add_later"
    }
    tariff_add_new = {
        "xpath": "//button[contains(., 'Добавить новый тариф')]",
        "name": "tariff_add_new"
    }
    tariff_appoint = {
        "xpath": "//button[contains(., 'Назначить тариф')]",
        "name": "tariff_appoint",
        "reference_xpath": "//div[@class='ant-modal-confirm-content' and text()='ДУ к договору было успешно создано']",
        "reference": "ДУ к договору было успешно создано"
    }
    select_tariff_radio_button = {
        "xpath": "//span[@class='ant-radio']",
        "name": "select_tariff_radio_button"
    }
    delete_extra_agr_button = {
        "xpath": "//button[@title='Удалить']",
        "name": "delete_extra_agr_button"
    }
    yes_button = {
        "xpath": "//div[contains(@class, 'ant-modal')]"
                 "//button[@class='ant-btn ant-btn-primary' and span[normalize-space(.)='Да']]",
        "name": "yes_button"
    }

    def open_delete_extra_agreement(self, number: str) -> None:
        button = {
            "xpath": f"//*[self::tr or @role='row'][.//*[not(*) and normalize-space(.)='{number}']]"
                     "//button[@title='Удалить']",
            "name": "delete_extra_agreement_by_number"
        }
        element = self.get_element(button)['element']
        assert len(self.driver.find_elements(By.XPATH, button['xpath'])) == 1, (
            f"Кнопка удаления ДУ {number} должна быть уникальной"
        )
        element.click()
