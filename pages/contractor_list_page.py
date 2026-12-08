from base.base_class import Base


class ContractorList(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    responsible_dialog = {
        "xpath": "//div[contains(concat(' ', normalize-space(@class), ' '), ' ant-modal-body ')]"
                 "[.//*[normalize-space(text())='Список Контрагентов']]",
        "name": "responsible_contractors_dialog",
    }

    def responsible_contractor_row(self, *, inn=None, name=None):
        body = "//div[contains(concat(' ', normalize-space(@class), ' '), ' ant-table-body ')]"
        row = self.responsible_dialog["xpath"] + body + "//tbody/tr[@data-row-key]"
        if inn is not None:
            row += f"[td[3][normalize-space(.)='{inn}']]"
        if name is not None:
            row += f"[td[6][contains(normalize-space(.), '{name}')]]"
        return {"name": f"Подрядчик в окне назначения ({inn or ''} {name or ''})", "xpath": row}

    def check_responsible_filter(self, field, value, *, included, excluded):
        for row in excluded:
            self.get_element(row, wait_type="visible")

        self.input_in_field(field, value)
        for row in excluded:
            self.get_element(row, wait_type="invisibility")
        self.get_element(included, wait_type="visible")

        self.backspace_and_input(field, "")
        for row in excluded:
            self.get_element(row, wait_type="visible")

    contractor_inn = {
        "xpath": "//input[@placeholder='ИНН']",
        "name": "contractor_inn"
    }
    contractor_name = {
        "xpath": "//div[@class='table-filters-main-zone']//div[2]//div[1]//div[2]//div[1]//span[1]//span[1]//input[1]",
        "name": "contractor_name"
    }
    contractor_role = {
        "xpath": "//div[@class='ant-select-selection__placeholder']",
        "name": "contractor_role"
    }
    role_cross = {
        "xpath": "//i[@aria-label='icon: close-circle']//*[name()='svg']",
        "name": "role_cross"
    }
    first_role = {
        "xpath": "//li[@title='Подрядчик']",
        "name": "first_role"
    }
    second_role = {
        "xpath": "//li[@title='Экспедитор']",
        "name": "second_role"
    }
    contractor_role_modified = {
        "xpath": "//div[@class='ant-select-selection__rendered']",
        "name": "contractor_role_modified"
    }
    cancel_button = {
        "xpath": "//div[@class='ant-modal-body']//button[1]",
        "name": "cancel_button"
    }


    user_fio = {
        "xpath": "//input[@placeholder='Ф.И.О. пользователя']",
        "name": "user_fio"
    }
    user_email = {
        "xpath": "//input[@placeholder='Email']",
        "name": "user_email"
    }




