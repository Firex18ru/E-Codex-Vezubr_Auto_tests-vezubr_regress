from base.base_class import Base


class CustomFieldParam(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    add_ru = {
        "xpath": "//input[@class='ant-input']",
        "name": "add_ru",
    }
    add_en = {
        "xpath": "(//input[@class='ant-input'])[2]",
        "name": "add_en",
        "reference_xpath": "//span[text()='Наименование поля на латинице']/following::input"
    }
    add_role = {
        "xpath": "//div[@class='ant-select-selection__rendered']",
        "name": "add_role"
    }
    add_type = {
        "xpath": "(//div[@class='ant-select-selection__rendered'])[2]",
        "name": "add_type"
    }
    click_save = {
        "xpath": "//button[@class='ant-btn margin-right-16']/following-sibling::button[1]",
        "name": "click_save",
        #"reference_xpath": "//button[@class='ant-btn margin-right-16']/following-sibling::button[1]"
    }
    click_ok = {
        "xpath": "//div[contains(@class,'ant-modal-confirm-btns')]//button[normalize-space(.)='OK']",
        "name": "click_ok",
        "reference_xpath": "//div[@class='ant-modal-confirm-content']",
        "reference": "Поле успешно создано"
    }
    click_meaning = {
        "xpath": "//button[normalize-space(.)='Добавить значение']",
        "name": "click_meaning"
    }
    unic_n = {
        "xpath": "//input[@placeholder='Уникальный номер значения']",
        "name": "unic_n"
    }
    named_n = {
        "xpath": "//input[@placeholder='Наименование значения']",
        "name": "named_n"
    }
    confirm_add = {
        "xpath": (
            "//div[contains(@class,'ant-modal-content')][.//input[@placeholder='Наименование значения']]"
            "//button[normalize-space(.)='Сохранить']"
        ),
        "name": "confirm_add",
    }

    def wait_for_choice(self, number, name):
        self.get_element({
            "name": "custom_field_choice",
            "xpath": (
                f"//tr[td[normalize-space(.)='{number}'] and td[normalize-space(.)='{name}']]"
            ),
        }, wait_type="visible")
