import time
import random
from base.base_class import Base


class DriverAdd(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    driver_owner_button = {
        "xpath": "//button[contains(@class, 'vz-form-item') and .//div[@class='ant-input flexbox']]",
        "name": "driver_owner_button"
    }
    select_first_radio = {
        "xpath": "//td[@class='ant-table-selection-column']",
        "name": "select_first_radio"
    }
    confirm_owner_button = {
        "xpath": "//button[@class='ant-btn margin-left-15 ant-btn-primary']",
        "name": "confirm_owner_button"
    }
    surname_input = {
        "xpath": "//input[@id='surname']",
        "name": "surname_input"
    }
    name_input = {
        "xpath": "//input[@id='name']",
        "name": "name_input"
    }
    patronymic_input = {
        "xpath": "//input[@id='patronymic']",
        "name": "patronymic_input"
    }
    passport_id_input = {
        "xpath": "//input[@id='passportId']",
        "name": "passport_id_input"
    }
    passport_by_input = {
        "xpath": "//input[@id='passportIssuedBy']",
        "name": "passport_by_input"
    }
    passport_code_input = {
        "xpath": "//input[@id='passportUnitCode']",
        "name": "passport_code_input"
    }
    """Date of birth"""
    date_of_birth_input = {
        "xpath": "//*[@id='dateOfBirth']/div/input",
        "name": "date_of_birth_input"
    }
    """Passport issued at date"""
    passport_date_input = {
        "xpath": "//*[@id='passportIssuedAtDate']/div/input",
        "name": "passport_date_input"
    }
    driver_inn_input = {
        "xpath": "//input[@id='inn']",
        "name": "driver_inn_input"
    }
    license_id_input = {
        "xpath": "//input[@id='driverLicenseId']",
        "name": "license_id_input"
    }
    """Driver license expires at date"""
    license_date_reset = {
        "xpath": "//*[@id='driverLicenseExpiresAtDate']/div/i[1]",
        "name": "license_date_reset"
    }
    license_date_input_close = {
        "xpath": "//*[@id='driverLicenseExpiresAtDate']/div/input",
        "name": "license_date_input_close"
    }
    license_date_input_open = {
        "xpath": "//input[@class='ant-calendar-input ']",
        "name": "license_date_input_open"
    }
    license_toggl = {
        "xpath": "//*[@id='dlRusResident']",
        "name": "license_toggl"
    }
    license_issued_by_input = {
        "xpath": "//*[@id='driverLicenseIssuedBy']",
        "name": "license_issued_by_input"
    }
    license_issued_please_input = {
        "xpath": "//*[@id='driverLicensePlaceOfBirth']",
        "name": "license_issued_please_input"
    }
    license_issued_date_input = {
        "xpath": "(//input[contains(@class, 'ant-calendar-picker-input') and @placeholder='дд.мм.гггг'])[4]",
        "name": "license_issued_date_input"
    }
    app_phone_input = {
        "xpath": "//input[@id='applicationPhone']",
        "name": "app_phone_input"
    }
    contact_phone_input = {
        "xpath": "//input[@id='contactPhone']",
        "name": "contact_phone_input"
    }
    reg_address_input = {
        "xpath": "//input[@id='registrationAddress']",
        "name": "reg_address_input"
    }
    fact_address_input = {
        "xpath": "//input[@id='factAddress']",
        "name": "fact_address_input"
    }
    """Sanitary book date"""
    sanitary_book_toggl = {
        "xpath": "//*[@id='hasSanitaryBook']",
        "name": "sanitary_book_toggl"
    }
    sanitary_book_date_input_close = {
        "xpath": "//*[@id='sanitaryBookExpiresAtDate']/div/input",
        "name": "sanitary_book_date_input_close"
    }
    sanitary_book_date_input_open = {
        "xpath": "//input[@class='ant-calendar-input ']",
        "name": "sanitary_book_date_input_open"
    }
    create_driver_button = {
        "xpath": "//button[text()='Добавить водителя']",
        "name": "create_driver_button",
        "reference_xpath": "//span[@class='ant-modal-confirm-title' and text()='Водитель был успешно создан']",
        "reference": "Водитель был успешно создан"
    }
    # confirm_button = {
    #     "xpath": "//button[@class='ant-btn ant-btn-primary']",
    #     "name": "confirm_button"
    # }
    confirm_button = {
        "xpath": "//div[@class='ant-modal-confirm-btns']//button[@type='button']",
        "name": "confirm_button"
    }
    driver_edit_button = {
        "xpath": "//button[contains(text(), 'Редактировать Профиль')]",
        "name": "driver_edit_button"
    }
    passport_toggl = {
        "xpath": "//*[@id='passportRusResident']",
        "name": "sanitary_book_toggl"
    }
    """Driver country drop-down list"""
    driver_country_select = {
        "xpath": "//*[@id='country']",
        "name": "driver_country_select"
    }
    driver_city_input = {
        "xpath": "//*[@id='placeOfBirth']",
        "name": "driver_city_input"
    }
    save_button = {
        "xpath": "//button[@class='semi-wide margin-left-16 element-button theme-primary']",
        "name": "save_button",
        "reference_xpath": "//span[contains(text(), 'Данные водителя успешно обновлены')]",
        "reference": "Данные водителя успешно обновлены"
    }
    attach_button = {
        "xpath": "//button[@class='semi-wide element-button theme-primary']",
        "name": "attach_button"
    }
    # select_button = {
    #     "xpath": "//button[@type='button' and contains(@class, 'ant-btn')]",
    #     "name": "select_button"
    # }
    select_button = {
        "xpath": "//div[@class='assign-transport__list']//div[1]//div[2]//button[1]//img[1]",
        "name": "select_button"
    }
    unselect_button = {
        "xpath": "//button[.//img[@alt='xWhite']]",
        "name": "unselect_button"
    }
    assign_selected_button = {
        "xpath": "//button[.//span[text()='Назначить выбранных']]",
        "name": "assign_selected_button"
    }
    action_menu_button = {
        "xpath": "//span[@class='icon-content']",
        "name": "action_menu_button"
    }
    suspend_work_button = {
        "xpath": "//span[normalize-space()='Приостановить работу']",
        "name": "suspend_button"
    }
    ready_to_work_button = {
        "xpath": "//span[normalize-space()='Готов работать']",
        "name": "ready_to_work_button"
    }
    fire_button = {
        "xpath": "//span[normalize-space()='Уволить']",
        "name": "fire_button"
    }
    yes_button = {
        "xpath": "//button[.//span[text()='Да']]",
        "name": "yes_button",
        "reference_xpath": "//span[text()='OK']",
        "reference": "OK"
    }
    ok_button = {
        "xpath": "//button[.//span[text()='OK']]",
        "name": "calendar_ok_button"
    }
    work_as_loader_toggl = {
        "xpath": "//span[contains(text(), 'Готов работать как Грузчик')]",
        "name": "work_as_loader_toggl"
    }
    never_delegate_toggl = {
        "xpath": "//span[contains(text(), 'Никогда не делегировать')]",
        "name": "never_delegate_toggl"
    }

    contractor_name = {
        "xpath": "//div[@class='table-filters-main-zone']//div[2]//div[1]//div[2]//div[1]//span[1]//span[1]//input[1]",
        "name": "contractor_name"
    }

    tab_personal_data = {
        "xpath": "//a[contains(text(),'Личные данные')]",
        "name": "tab_personal_data"
    }
    tab_passport = {
        "xpath": "//a[contains(text(),'Паспорт')]",
        "name": "tab_passport"
    }
    tab_license = {
        "xpath": "//a[contains(text(),'ВУ')]",
        "name": "tab_license"
    }
    tab_history = {
        "xpath": "",
        "name": "tab_history"
    }

    """Driver EPD"""
    signatory_epd_toggl = {
        "xpath": "//button[@id='canSignDocument']",
        "name": "signatory_epd_toggl"
    }
    inn = {
        "xpath": "//input[@id='inn']",
        "name": "inn"
    }
    snils = {
        "xpath": "//input[@id='snils']",
        "name": "snils"
    }
    driver_position = {
        "xpath": "//input[@id='position']",
        "name": "driver_position"
    }
    confirmation_method = {
        "xpath": "//div[@id='confirmationType']//div[@class='ant-select-selection__rendered']",
        "name": "confirmation_method"
    }
    attorney_date = {
        "xpath": "//span[@id='attorneyDate']//input[@placeholder='дд.мм.гггг']",
        "name": "attorney_date"
    }
    attorney_date_today = {
        "xpath": "//a[contains(text(),'Сегодня')]",
        "name": "attorney_date_today"
    }
    attorney_number = {
        "xpath": "//input[@id='attorneyNumber']",
        "name": "attorney_number"
    }
    information_system_info = {
        "xpath": "//input[@id='informationSystemInfo']",
        "name": "information_system_info"
    }

    # Methods
    def add_base_driver(self) -> str:
        """
        Добавляет информацию о водителе. Включает заполнение личных данных, идентификационных номеров и адресов, а
        также управление санитарной книжкой. Процесс завершается созданием и подтверждением создания записи о водителе.

        Returns
        -------
        str
            Сгенерированная фамилия водителя.
        """
        # Ввод информации о водителе
        surname = f"Ф-{self.get_timestamp()}"
        self.input_in_field(self.surname_input, surname)
        self.input_in_field(self.name_input, f"И-{self.get_timestamp()}")
        self.input_in_field(self.patronymic_input, f"О-{self.get_timestamp()}")
        self.input_in_field(self.passport_id_input, self.random_value_float_str(1000000000, 9999999999))
        self.input_in_field(self.passport_by_input, "Верховный рулевой")
        self.input_in_field(self.passport_code_input, self.random_value_float_str(100000, 999999), click_first=True)
        self.input_in_field(self.license_id_input, self.random_value_float_str(1000000000, 9999999999))
        self.click_button(self.license_date_input_close)
        self.backspace_and_input(self.license_date_input_open, num=2, value="45")
        
        # Ввод контактной информации
        self.scroll_to_element(self.app_phone_input)
        self.click_outside()
        self.input_in_field(self.app_phone_input, self.random_value_float_str(9650000000, 9659999999), click_first=True)
        self.input_in_field(self.contact_phone_input, self.random_value_float_str(9650000000, 9659999999),
                            click_first=True)
        self.input_in_field(self.reg_address_input, "Мой адрес – Не дом и не улица")
        self.input_in_field(self.fact_address_input, "Мой адрес – Советский Союз.")
        
        # Управление настройками санитарной книжки и подтверждение создания водителя
        self.click_button(self.sanitary_book_toggl)
        self.click_button(self.create_driver_button, do_assert=True)
        self.click_button(self.confirm_button, wait="lst")
        
        return surname
    
    def add_base_inner_driver(self) -> str:
        """
        Добавляет информацию о водителе внутреннего перевозчика. Включает выбор владельца, заполнение личных данных,
        идентификационных номеров и адресов, а также управление санитарной книжкой. Процесс завершается созданием и
        подтверждением создания записи о водителе.

        Returns
        -------
        str
            Сгенерированная фамилия водителя.
        """
        # Выбор владельца водителя
        # self.click_button(self.driver_owner_button, wait="lst")
        self.click_button(self.driver_owner_button)
        time.sleep(5)
        self.input_in_field(self.contractor_name, value='яндекс')
        time.sleep(2)
        self.click_button(self.select_first_radio, wait_type='clickable')
        self.click_button(self.confirm_owner_button)
        
        # Ввод информации о водителе
        surname = f"ВФ-{self.get_timestamp()}"
        self.input_in_field(self.surname_input, surname)
        self.input_in_field(self.name_input, f"ВИ-{self.get_timestamp()}")
        self.input_in_field(self.patronymic_input, f"ВО-{self.get_timestamp()}")
        self.input_in_field(self.passport_id_input, self.random_value_float_str(1000000000, 9999999999))
        self.input_in_field(self.passport_by_input, "Верховный рулевой")
        self.input_in_field(self.passport_code_input, self.random_value_float_str(100000, 999999), click_first=True)
        self.input_in_field(self.license_id_input, self.random_value_float_str(1000000000, 9999999999))
        self.click_button(self.license_date_input_close)
        self.backspace_and_input(self.license_date_input_open, num=2, value="45", press_enter=True)
        # self.click_outside()
        time.sleep(1)
        
        # Ввод контактной информации
        self.input_in_field(self.app_phone_input, self.random_value_float_str(9650000000, 9659999999), click_first=True)
        self.input_in_field(self.contact_phone_input, self.random_value_float_str(9650000000, 9659999999),
                            click_first=True)
        self.input_in_field(self.reg_address_input, "РФ г. Мурманск, ул. Книповича 21к2 квартира 833")
        self.input_in_field(self.fact_address_input, "Мурманская область, г. Мурманск, ул. Новое Плато д.12 кв.52")
        
        # Управление настройками санитарной книжки и подтверждение создания водителя
        self.click_button(self.sanitary_book_toggl)
        self.click_button(self.create_driver_button, do_assert=True)
        self.click_button(self.confirm_button, wait="lst")
        
        return surname


