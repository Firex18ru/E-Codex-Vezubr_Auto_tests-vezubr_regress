import random
import string
from typing import NoReturn
from base.base_class import Base


class TransportAdd(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    """Transport types drop-down list"""
    vehicle_type_select = {
        "xpath": "//*[@id='main']/div/div[3]/div[2]/div/div[2]/div/div/div/div/div/label/div/div[1]/div/div/div",
        "name": "vehicle_type_select"
    }
    vehicle_owner_select = {
        "xpath": "//div[@class='ant-input flexbox ']",
        "name": "vehicle_owner_select"
    }
    plate_number_input = {
        "xpath": "//input[@name='plateNumber']",
        "name": "plate_number_input"
    }
    mark_model_input = {
        "xpath": "//input[@name='markAndModel']",
        "name": "mark_model_input"
    }
    """Owner types drop-down list"""
    owner_types_select = {
        "xpath": "//span[contains(text(), 'Собственник')]",
        "name": "owner_types_select"
    }
    """Year of issue drop-down list"""
    year_select = {
        "xpath": "//span[contains(text(), 'Год Выпуска')]",
        "name": "year_select"
    }
    """Vehicle categories drop-down list"""
    vehicle_categories_select = {
        "xpath": "//span[contains(text(), 'Тип автоперевозки')]",
        "name": "vehicle_categories_select"
    }
    """Vehicle body types drop-down list"""
    vehicle_body_types_select = {
        "xpath": "//span[contains(text(), 'Подходящие типы кузова')]",
        "name": "vehicle_body_types_select"
    }
    capacity_input = {
        "xpath": "//input[@name='liftingCapacityInKg']",
        "name": "capacity_input"
    }
    volume_input = {
        "xpath": "//input[@name='volume']",
        "name": "volume_input"
    }
    pallets_input = {
        "xpath": "//input[@name='palletsCapacity']",
        "name": "pallets_input"
    }
    height_from_ground_input = {
        "xpath": "//input[@name='heightFromGroundInCm']",
        "name": "height_from_ground_input"
    }
    crane_capacity_input = {
        "xpath": "//input[@name='craneCapacity']",
        "name": "crane_capacity_input"
    }
    crane_length_input = {
        "xpath": "//input[@name='craneLength']",
        "name": "crane_length_input"
    }
    compartment_count_input = {
        "xpath": "//input[@name='compartmentCount']",
        "name": "compartment_count_input"
    }
    car_count_input = {
        "xpath": "//input[@name='carCount']",
        "name": "car_count_input"
    }
    # create_vehicle_button = {
    #     "xpath": "//button[contains(@class, 'ant-btn-primary') and .//span[text()='Создать ТС']]",
    #     "name": "create_vehicle_button",
    #     "reference_xpath": "//span[@class='ant-modal-confirm-title' and contains(text(), 'успешно создан')]",
    #     "reference": ".* успешно создан.*"
    # }
    # create_vehicle_button = {
    #     "xpath": "//button[contains(@class, 'ant-btn-primary') and .//span[text()='Создать ТС']]",
    #     "name": "create_vehicle_button",
    #     "reference_xpath": "//span[@class='ant-modal-confirm-title' and contains(text(), 'успешно создан')]",
    #     "reference": "ТС было успешно создано"
    # }
    create_transport_button = {
        "xpath": "//button[contains(@class, 'ant-btn-primary') and .//span[text()='Создать ТС']]",
        "name": "create_transport_button",
        "reference_xpath": "//span[@class='ant-modal-confirm-title' and contains(text(), 'успешно создан')]",
        "reference": "ТС было успешно создано"
    }
    create_trailer_button = {
        "xpath": "//button[contains(@class, 'ant-btn-primary') and .//span[text()='Создать ТС']]",
        "name": "create_trailer_button",
        "reference_xpath": "//span[@class='ant-modal-confirm-title' and contains(text(), 'успешно создан')]",
        "reference": "Полуприцеп был успешно создан"
    }
    create_tractor_button = {
        "xpath": "//button[contains(@class, 'ant-btn-primary') and .//span[text()='Создать ТС']]",
        "name": "create_tractor_button",
        "reference_xpath": "//span[@class='ant-modal-confirm-title' and contains(text(), 'успешно создан')]",
        "reference": "Тягач был успешно создан"
    }
    edit_confirm_transport_button = {
        "xpath": "//button[contains(@class, 'ant-btn-primary') and .//span[text()='Сохранить']]",
        "name": "edit_confirm_transport_button",
        "reference_xpath": "//span[contains(text(), 'успешно обновлен')]",
        "reference": "Транспорт успешно обновлен"
    }
    edit_confirm_trailer_button = {
        "xpath": "//button[contains(@class, 'ant-btn-primary') and .//span[text()='Сохранить']]",
        "name": "edit_confirm_trailer_button",
        "reference_xpath": "//span[contains(text(), 'успешно обновлен')]",
        "reference": "Полуприцеп успешно обновлен"
    }
    edit_confirm_tractor_button = {
        "xpath": "//button[contains(@class, 'ant-btn-primary') and .//span[text()='Сохранить']]",
        "name": "edit_confirm_tractor_button",
        "reference_xpath": "//span[contains(text(), 'успешно обновлен')]",
        "reference": "Данные тягача успешно обновлены"
    }
    confirm_button = {
        "xpath": "//div[@class='ant-modal-confirm-btns']//button[@type='button']",
        "name": "confirm_button"
    }
    # confirm_button = {
    #     "xpath": "//button[@class='ant-btn ant-btn-primary']",
    #     "name": "confirm_button"
    # }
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
    number_passengers_select = {
        "xpath": "//span[contains(text(), 'Пассажиров (без учета водителя)')]",
        "name": "number_passengers_select"
    }
    platform_height_input = {
        "xpath": "//input[@name='platformHeight']",
        "name": "platform_height_input"
    }
    platform_length_input = {
        "xpath": "//input[@name='platformLength']",
        "name": "platform_length_input"
    }
    edit_button = {
        "xpath": "//button[contains(text(), 'Редактировать')]",
        "name": "edit_button"
    }
    hydro_lift_toggl = {
        "xpath": "//span[contains(text(), 'Наличие гидроборта')]",
        "name": "hydro_lift_toggl"
    }
    gps_monitoring_toggl = {
        "xpath": "//span[contains(text(), 'Наличие GPS датчика')]",
        "name": "gps_monitoring_toggl"
    }
    pallets_jack_toggl = {
        "xpath": "//span[contains(text(), 'Наличие рохлы')]",
        "name": "hydro_lift_toggl"
    }
    conics_toggl = {
        "xpath": "//span[contains(text(), 'Наличие коников')]",
        "name": "conics_toggl"
    }
    strap_toggl = {
        "xpath": "//span[contains(text(), 'Наличие ремней')]",
        "name": "strap_toggl"
    }
    chain_toggl = {
        "xpath": "//span[contains(text(), 'Наличие цепи')]",
        "name": "chain_toggl"
    }
    tarpaulin_toggl = {
        "xpath": "//span[contains(text(), 'Наличие брезента')]",
        "name": "tarpaulin_toggl"
    }
    net_toggl = {
        "xpath": "//span[contains(text(), 'Наличие сети')]",
        "name": "net_toggl"
    }
    wheel_chock_toggl = {
        "xpath": "//span[contains(text(), 'Наличие башмаков')]",
        "name": "wheel_chock_toggl"
    }
    corner_pillar_toggl = {
        "xpath": "//span[contains(text(), 'Наличие угловых стоек')]",
        "name": "corner_pillar_toggl"
    }
    doppel_stock_toggl = {
        "xpath": "//span[contains(text(), 'Наличие допельштока')]",
        "name": "doppel_stock_toggl"
    }
    wooden_floor_toggl = {
        "xpath": "//span[contains(text(), 'Наличие деревянного пола')]",
        "name": "wooden_floor_toggl"
    }
    side_loading_toggl = {
        "xpath": "//span[contains(text(), 'Боковая погрузка')]",
        "name": "side_loading_toggl"
    }
    top_loading_toggl = {
        "xpath": "//span[contains(text(), 'Верхняя погрузка')]",
        "name": "top_loading_toggl"
    }
    covered_body_toggl = {
        "xpath": "//span[contains(text(), 'Крытый кузов')]",
        "name": "covered_body_toggl"
    }
    sanitation_toggl = {
        "xpath": "//span[contains(text(), 'Договор о санитарной обработке')]",
        "name": "sanitation_toggl"
    }
    sanitary_date_button = {
        "xpath": "//input[@name='sanitaryPassportExpiresAtDate']",
        "name": "sanitary_date_button"
    }
    calendar_input = {
        "xpath": "//input[@class='ant-calendar-input ']",
        "name": "calendar_input"
    }
    first_pass_type_select = {
        "xpath": "//label[contains(@class, 'vz-form-item') and .//span[contains(@class, 'vz-form-item__label') and "
                 "contains(text(), 'Тип пропуска')]]//div[contains(@class, 'ant-select-selection__rendered')]",
        "name": "first_pass_type_select"
    }
    second_pass_type_select = {
        "xpath": "(//label[contains(@class, 'vz-form-item') and .//span[contains(@class, 'vz-form-item__label') and "
                 "contains(text(), 'Тип пропуска')]]//div[contains(@class, 'ant-select-selection__rendered')])[2]",
        "name": "second_pass_type_select"
    }
    third_pass_type_select = {
        "xpath": "(//label[contains(@class, 'vz-form-item') and .//span[contains(@class, 'vz-form-item__label') and "
                 "contains(text(), 'Тип пропуска')]]//div[contains(@class, 'ant-select-selection__rendered')])[3]",
        "name": "third_pass_type_select"
    }
    first_pass_date_button = {
        "xpath": "(//input[@class='ant-calendar-picker-input ant-input'])[2]",
        "name": "first_pass_date_button"
    }
    second_pass_date_button = {
        "xpath": "(//input[@class='ant-calendar-picker-input ant-input'])[3]",
        "name": "second_pass_date_button"
    }
    third_pass_date_button = {
        "xpath": "(//input[@class='ant-calendar-picker-input ant-input'])[4]",
        "name": "third_pass_date_button"
    }
    tractor_first_pass_date_button = {
        "xpath": "(//input[@class='ant-calendar-picker-input ant-input'])[1]",
        "name": "tractor_first_pass_date_button"
    }
    tractor_second_pass_date_button = {
        "xpath": "(//input[@class='ant-calendar-picker-input ant-input'])[2]",
        "name": "tractor_second_pass_date_button"
    }
    tractor_third_pass_date_button = {
        "xpath": "(//input[@class='ant-calendar-picker-input ant-input'])[3]",
        "name": "tractor_third_pass_date_button"
    }
    close_circle_button = {
        "xpath": "//i[@aria-label='icon: close-circle']",
        "name": "close_circle_button"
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
        "xpath": "//div[@class='assign-driver__list']//div[1]//div[3]//button[1]//img[1]",
        "name": "select_button"
    }
    select_tractor_button = {
        "xpath": "//div[@class='assign-tractor__list']//div[1]//div[3]//button[1]//img[1]",
        "name": "select_tractor_button"
    }
    select_trailer_button = {
        "xpath": "//div[@class='assign-trailer__list']//div[1]//div[3]//button[1]//img[1]",
        "name": "select_trailer_button"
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
    suspend_button = {
        "xpath": "//span[normalize-space()='Временно приостановить']",
        "name": "suspend_button"
    }
    resume_button = {
        "xpath": "//span[normalize-space()='Возобновить']",
        "name": "resume_button"
    }
    exploitation_finish_button = {
        "xpath": "//span[normalize-space()='Эксплуатация завершена']",
        "name": "exploitation_finish_button"
    }
    
    def all_additional_params_without_gps(self) -> NoReturn:
        """
        Активирует различные транспортные опции в интерфейсе, исключая GPS. Опции включают гидролифт,
        рохлю, коники, стяжные ремни, цепи, тенты, сетки, упоры для колес, угловые стойки, двойные полы и
        деревянные полы. Метод кликает по переключателям каждой опции для их активации или деактивации.

        Parameters
        ----------
        Нет входных параметров.

        Returns
        -------
        NoReturn
            Метод не возвращает значения, но вызывает изменения на веб-странице, активируя указанные опции.
        """
        buttons_to_click = [
            self.hydro_lift_toggl,
            self.pallets_jack_toggl,
            self.conics_toggl,
            self.strap_toggl,
            self.chain_toggl,
            self.tarpaulin_toggl,
            self.net_toggl,
            self.wheel_chock_toggl,
            self.corner_pillar_toggl,
            self.doppel_stock_toggl,
            self.wooden_floor_toggl
        ]
        for button in buttons_to_click:
            self.click_button(button)

    """Документы подтверждающие собственность"""
    owner_document_name = {
        "xpath": "//input[@name='title']",
        "name": "owner_document_name"
    }
    owner_document_number = {
        "xpath": "//input[@name='documentNr']",
        "name": "owner_document_number"
    }
    owner_document_date = {
        "xpath": "//input[@placeholder='дд.мм.гггг']",
        "name": "owner_document_date"
    }
    owner_document_inn = {
        "xpath": "//input[@name='ownerInn']",
        "name": "owner_document_inn"
    }
    owner_document_organization = {
        "xpath": "//input[@name='ownerTitle']",
        "name": "owner_document_organization"
    }
    owner_document_date_today = {
        "xpath": "//a[contains(text(),'Сегодня')]",
        "name": "owner_document_date_today"
    }
    calendar_select_one = {
        "xpath": "//div[@class='transport-form__tabs']//div[1]//div[1]//div[2]//label[1]//div[1]//div[1]//span[1]//div[1]//input[1]",
        "name": "calendar_select_one"
    }
    calendar_select_two = {
        "xpath": "//div[@class='vz-form-group']//div//div[2]//div[1]//div[2]//label[1]//div[1]//div[1]//span[1]//div[1]//input[1]",
        "name": "calendar_select_two"
    }
    calendar_select_three = {
        "xpath": "//div[@class='transport-form__wrapper']//div[3]//div[1]//div[2]//label[1]//div[1]//div[1]//span[1]//div[1]//input[1]",
        "name": "calendar_select_three"
    }
    input_date_button_one = {
        "xpath": "//input[contains(@class,'ant-calendar-input')]",
        "name": "input_date_button_one"
    }
    input_date_button_two = {
        "xpath": "//input[contains(@class,'ant-calendar-input')]",
        "name": "input_date_button_two"
    }
    input_date_button_three = {
        "xpath": "//input[contains(@class,'ant-calendar-input')]",
        "name": "input_date_button_three"
    }
    cross_pass_type_one = {
        "xpath": "//div[@class='vz-form-group']//div//div[2]//div[1]//div[1]//label[1]//div[1]//div[1]//div[1]//div[1]//span[1]//i[1]//*[name()='svg']//*[name()='path' and contains(@d,'M512 64C26')]",
        "name": "cross_pass_type_one"
    }
    cross_pass_type_two = {
        "xpath": "//div[@class='vz-form-group']//div[3]//div[1]//div[1]//label[1]//div[1]//div[1]//div[1]//div[1]//span[1]//i[1]//*[name()='svg']//*[name()='path' and contains(@d,'M512 64C26')]",
        "name": "cross_pass_type_two"
    }


    vin_number = {
        "xpath": "//input[@placeholder='VIN']",
        "name": "vin_number"
    }

    def generate_vin(self):
        """Генерирует VIN номер автомобиля"""

        vin_chars = "ABCDEFGHJKLMNPRSTUVWXYZ0123456789"

        translit = {
            **{str(i): i for i in range(10)},
            **dict(zip("ABCDEFGHJKLMNPRSTUVWXYZ",
                       [1,2,3,4,5,6,7,8,1,2,3,4,5,7,9,2,3,4,5,6,7,8,9]))
        }

        weights = [8, 7, 6, 5, 4, 3, 2, 10, 0,
                   9, 8, 7, 6, 5, 4, 3, 2]

        # генерируем VIN с заглушкой
        vin = [random.choice(vin_chars) for _ in range(17)]
        vin[8] = '0'  # временно

        # считаем check digit
        total = 0
        for i, char in enumerate(vin):
            total += translit[char] * weights[i]

        remainder = total % 11
        vin[8] = 'X' if remainder == 10 else str(remainder)

        return ''.join(vin)



