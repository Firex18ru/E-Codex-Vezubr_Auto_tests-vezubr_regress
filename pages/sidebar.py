from base.base_class import Base
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class SideBar(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    def open_counterparties_list(self, option: dict) -> None:
        self.move_to_element(self.contractor_hover)

        def receives_pointer(driver):
            item = driver.find_element(By.XPATH, option["xpath"])
            return driver.execute_script(
                """
                const item = arguments[0];
                const rect = item.getBoundingClientRect();
                const hit = document.elementFromPoint(
                    (rect.left + rect.right) / 2, (rect.top + rect.bottom) / 2
                );
                return item.contains(hit);
                """,
                item,
            )

        WebDriverWait(self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)).until(
            receives_pointer, f"Пункт меню {option['name']} не принимает клик"
        )
        self.click_button(option, do_assert=True, wait="lst")

    # Locators
    new_order_reference_xpath = "//*[@id='main']/div/div[3]/div[2]/div/div/div[1]/h3"
    base_reference_xpath = "//h2[@class='big-title title-bold']"
    instructions_reference = "/html/body/div[1]/div/div/div[2]/div/div[1]/nav/div[1]/div[1]/a/div/div[2]/span"


    """Sidebar"""
    sidebar_button = {
        "xpath": ("//button[@class='border narrow light-bold notBlocked top-nav__sidebar "
                  "button-icon-menuHamburgerOrange element-button-icon element-button theme-simple']"),
        "name": "sidebar_button"
    }

    """Delivery Monitor"""
    delivery_monitor_button = {
        "xpath": "//li[@id='requestMonitor']",
        "name": "delivery_monitor_button",
        "reference_xpath": "//li[@id='requestMonitor']",
        "reference": "МОНИТОРИНГ FTL ЗАЯВОК"
    }

    """New Requests"""
    new_order_hover = {
        "xpath": "//li[contains(@class,'ant-menu-submenu ant-menu-submenu-vertical')]",
        "name": "new_order_hover"
    }
    new_order_hover_lkz = {
        "xpath": ("//li[@role='menuitem']/div[contains(@class,'ant-menu-submenu-title') "
                  "and normalize-space()='Новая Заявка']"),
        "name": "new_order_hover_lkz"
    }
    new_delivery_request_button = {
        "xpath": "//ul[@id='newOrder$Menu']//li[@id='newRequestCargo']",
        "name": "new_delivery_request_button",
        "reference_xpath": "//div[@class='order-form__title']",
        "reference": "Создание Заявки"
    }
    new_delivery_regular_request_button = {
        "xpath": "//ul[@id='newOrder$Menu']//li[@id='newRequestRegular']",
        "name": "new_delivery_regular_request_button",
        "reference_xpath": "//div[@class='order-form__title']",
        "reference": "Создание Шаблона Заявки"
    }
    new_additional_request_button = {
        "xpath": "//li[@id='newAdditionalRequest']",
        "name": "new_additional_request_button",
        "reference_xpath": "",
        "reference": "Создание Заявки на Дополнительную услугу"
    }

    """Requests"""
    requests_hover = {
        "xpath": "//span[@class='route-name no-events' and text()='Заявки']",
        "name": "requests_hover"
    }
    cdr_active_list_button = {
        "xpath": "//ul[@id='requests$Menu']//li[@id='requestsLtl']",
        "name": "cdr_active_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Заявки на доставку Груза"
    }
    delivery_regular_list_button = {
        "xpath": "//li[@id='requestsFtlRegular']",
        "name": "delivery_regular_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Регулярные FTL Заявки"
    }
    routing_results_button = {
        "xpath": "//li[@id='requestsRouting']",
        "name": "routing_results_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Результаты Маршрутизации"
    }
    asr_active_list_button = {
        "xpath": "//li[@id='additonalServicesList']",
        "name": "asr_active_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Заявки на доп. услуги"
    }

    """Assignments"""
    assignments_hover = {
        "xpath": "//span[@class='route-name no-events' and text()='Задания']",
        "name": "assignments_hover"
    }
    tasks_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Задания')]",
        "name": "tasks_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Задания"
    }
    cargo_place_list_button = {
        "xpath": "//li[@id='assignmentsList']",
        "name": "cargo_place_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Грузоместа"
    }
    dispatch_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Отправления')]",
        "name": "dispatch_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Отправления"
    }

    """Contractor"""
    contractor_hover = {
        "xpath": "//span[@class='route-name no-events' and text()='Контрагенты']",
        "name": "contractor_hover"
    }
    clients_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Заказчики')]",
        "name": "clients_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Список контрагентов"
    }
    producers_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Подрядчики')]",
        "name": "producers_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Список контрагентов"
    }
    insurers_list_button = {
        "xpath": "//li[contains(.,'Страховые компании')]",
        "name": "insurers_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Страховщики"
    }
    go_gp_list_button = {
        "xpath": "//li[@id='shipperConsignee']",
        "name": "go_gp_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Организации на адресах"
    }

    """Registries"""
    registries_hover = {
        "xpath": "//span[@class='route-name no-events' and text()='Реестры']",
        "name": "registries_hover"
    }
    registries_list_button = {
        "xpath": "//li[@id='registriesRequestListIncoming']",
        "name": "registries_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Реестры от перевозчика"
    }
    reg_client_create_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Сформировать')]",
        "name": "reg_client_create_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Формирование реестров для Заказчика"
    }
    reg_producer_create_list_button = {
        "xpath": "(//li[contains(@class, 'ant-menu-item') and contains(., 'Сформировать')])[2]",
        "name": "reg_producer_create_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Формирование реестров от Подрядчика"
    }
    registries_client_list_button = {
        "xpath": "//li[@id='registriesRequestListOutgoing']",
        "name": "registries_client_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Реестры для заказчика"
    }
    registries_producer_list_button = {
        "xpath": "//li[@id='registriesRequestListIncoming']",
        "name": "registries_producer_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Реестры от перевозчика"
    }

    """Documents"""
    documents_hover = {
        "xpath": "//span[@class='route-name no-events' and text()='Документы ЭПД']",
        "name": "documents_hover"
    }
    # documents_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Документооборот']",
    #     "name": "documents_hover"
    # }
    ezz_list_button = {
        "xpath": "//li[@id='electronicApplication']",
        "name": "ezz_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "ЭЗЗ"
    }
    etrn_list_button = {
        "xpath": "//li[@id='etrnDocuments']",
        "name": "etrn_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "ЭТрН"
    }
    eer_list_button = {
        "xpath": "//li[@id='eerDocuments']",
        "name": "eer_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "ЭЭР"
    }
    epe_list_button = {
        "xpath": "//li[@id='epeDocuments']",
        "name": "epe_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "ЭПЭ"
    }
    # transport_doc_new_list_button = {
    #     "xpath": "//li[@id='transportDocumentsRequests']",
    #     "name": "transport_doc_new_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Перевозочные документы (NEW - Заявки)"
    # }
    for_signing_list_button = {
        "xpath": "//li[@id='signatureDocuments']",
        "name": "for_signing_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Титулы"
    }
    paper_documents_list_button = {
        "xpath": "//li[@id='transportDocumentsRequests']",
        "name": "paper_documents_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Бумажные документы"
    }

    """Directories"""
    directories_hover = {
        "xpath": "//span[@class='route-name no-events' and text()='Справочники']",
        "name": "directories_hover"
    }
    addresses_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Адреса')]",
        "name": "addresses_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Адреса"
    }
    tariffs_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Тарифы')]",
        "name": "tariffs_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Тарифы"
    }
    drivers_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Водители')]",
        "name": "drivers_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Водители"
    }
    transports_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Т/С')]",
        "name": "transports_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Транспортные средства"
    }
    tractors_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Тягачи')]",
        "name": "tractors_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Тягачи"
    }
    trailers_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Полуприцепы')]",
        "name": "trailers_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Полуприцепы"
    }
    loaders_list_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Специалисты')]",
        "name": "loaders_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Специалисты"
    }

    """Orders (OLD)"""
    # orders_old_hover = {
    #     "xpath": "(//div[@class='flexbox size-1 align-right justify-right'])[7]",
    #     "name": "orders_old_hover"
    # }
    orders_old_hover = {
        "xpath": "//span[@class='route-name no-events' and text()='Рейсы OLD версия']",
        "name": "orders_old_hover"
    }
    # orders_old_hover_lkp = {
    #     "xpath": "//div[@class='flexbox sidebar sidebar--open']//li[7]",
    #     "name": "orders_old_hover"
    # }
    monitor_button = {
        "xpath": "//li[@id='monitor']",
        "name": "monitor_button",
        # "reference_xpath": "//*[@id='monitor-bargains']",
        # "reference": "ТОРГИ"
    }
    new_ftl_city_button = {
        "xpath": "//li[@id='newOrderCity']",
        "name": "new_ftl_city_button",
        "reference_xpath": new_order_reference_xpath,
        "reference": "Новый Заказ FTL перевозки"
    }
    new_ftl_inter_button = {
        "xpath": "//li[@id='newOrderIntercity']",
        "name": "new_ftl_inter_button",
        "reference_xpath": new_order_reference_xpath,
        "reference": "Новый Заказ FTL перевозки"
    }
    ftl_active_list_button = {
        "xpath": "//li[@id='requestsActive']",
        "name": "ftl_active_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Активные заявки"
    }
    new_ftl_regular_button = {
        "xpath": "//li[@id='newOrderRegular']",
        "name": "new_ftl_regular_button",
        "reference_xpath": new_order_reference_xpath,
        "reference": "Создание шаблона рейса"
    }
    new_loaders_button = {
        "xpath": "//li[@id='newOrderLoader']",
        "name": "new_loaders_button",
        "reference_xpath": new_order_reference_xpath,
        "reference": "Новый заказ ПРР"
    }
    ftl_list_button = {
        "xpath": "//li[@id='orders']",
        "name": "ftl_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Рейсы"
    }
    deferred_list_button = {
        "xpath": "//li[@id='ordersDeffered']",
        "name": "deferred_list_button_lkz",
        "reference_xpath": base_reference_xpath,
        "reference": "Отложенные рейсы"
    }
    regular_list_button = {
        "xpath": "//li[@id='ordersRegular']",
        "name": "regular_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Регулярные рейсы"
    }
    ftl_archive_list_button = {
        "xpath": "//li[@id='requestsAll']",
        "name": "ftl_archive_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Архив заявок"
    }
    transport_doc_old_list_button = {
        "xpath": "//li[@id='transportDocumentsOrders']",
        "name": "transport_doc_old_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Перевозочные документы (OLD - Рейсы)"
    }
    verification_doc_list_button = {
        "xpath": "//li[@id='documents']",
        "name": "verification_doc_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Проверка документов"
    }
    registries_old_list_button = {
        "xpath": "//li[@id='registriesList']",
        "name": "registries_old_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Реестры"
    }
    reg_client_create_old_list_button = {
        "xpath": "//li[@id='formRegistrySelf']",
        "name": "reg_client_create_old_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Формирование Реестра для Заказчика"
    }
    reg_client_create_old_list_button_lkp = {
        "xpath": "//li[@id='formRegistrySelf']",
        "name": "reg_client_create_old_list_button_lkp",
        "reference_xpath": base_reference_xpath,
        "reference": "Формирование реестра"
    }
    reg_producer_create_old_list_button = {
        "xpath": "//li[@id='formRegistryPrivate']",
        "name": "reg_producer_create_old_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Формирование Реестра от Подрядчика"
    }
    reg_client_old_list_button = {
        "xpath": "//li[@id='clientRegistries']",
        "name": "reg_client_old_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Реестры для заказчика"
    }
    reg_client_old_list_button_lkp = {
        "xpath": "//li[@id='clientRegistries']",
        "name": "reg_client_old_list_button_lkp",
        "reference_xpath": base_reference_xpath,
        "reference": "Реестры"
    }
    reg_producer_old_list_button = {
        "xpath": "//li[@id='producerRegistries']",
        "name": "reg_producer_create_old_list_button",
        "reference_xpath": base_reference_xpath,
        "reference": "Реестры от подрядчика"
    }


    """Profile"""
    profile_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Профиль')]",
        "name": "profile_button",
        "reference_xpath": "//*[@id='main']/div/div[3]/div[2]/div/div[1]/div[1]/h2",
        "reference": "Общая информация о профиле"
    }

    """Settings"""
    settings_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Настройки')]",
        "name": "settings_button",
        "reference_xpath": "//*[@id='main']/div/div[3]/div[2]/div/div[1]/div/div/h1",
        "reference": "Настройки"
    }

    """References"""
    instructions_hover = {
        "xpath": "//span[@class='route-name no-events' and text()='Инструкции']",
        "name": "instructions_hover"
    }
    # instructions_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Справка']",
    #     "name": "instructions_hover"
    # }
    instructions_client_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Грузовладелец')]",
        "name": "instructions_client_button",
        "reference_xpath": instructions_reference,
        "reference": "Инструкция для грузовладельцев."
    }
    instructions_producer_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Перевозчик')]",
        "name": "instructions_producer_button",
        "reference_xpath": instructions_reference,
        "reference": "Инструкция для перевозчиков."
    }
    instructions_dispatcher_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Экспедитор')]",
        "name": "instructions_dispatcher_button",
        "reference_xpath": instructions_reference,
        "reference": "Инструкция для экспедиторов."
    }
    instructions_app_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Моб. Приложение')]",
        "name": "instructions_app_button",
        "reference_xpath": instructions_reference,
        "reference": "Инструкция  для МП"
    }
    faq_button = {
        "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'F.A.Q.')]",
        "name": "faq_button",
        "reference_xpath": instructions_reference,
        "reference": "FAQ"
    }
    registration_EPD = {
        "xpath": "//span[@class='text-big close-menu'][contains(text(),'Регистрация в ЭПД')]",
        "name": "registration_EPD",
        "reference_xpath": instructions_reference,
        "reference": "Регистрация в ЭПД"
    }
    working_EPD = {
        "xpath": "//span[@class='text-big close-menu'][contains(text(),'Работа с ЭПД')]",
        "name": "working_EPD",
        "reference_xpath": instructions_reference,
        "reference": "Работа с ЭПД"
    }


    """Exit"""
    exit_button = {
        "xpath": "//a[contains(@class, 'sidebar__list-item') and contains(., 'Выход')]",
        "name": "exit_button"
    }





    # СТАРАЯ ВЕРСИЯ

    # """Sidebar"""
    # sidebar_button = {
    #     "xpath": ("//button[@class='border narrow light-bold notBlocked top-nav__sidebar "
    #               "button-icon-menuHamburgerOrange element-button-icon element-button theme-simple']"),
    #     "name": "sidebar_button"
    # }
    # """Monitor"""
    # monitor_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Монитор')]",
    #     "name": "monitor_button",
    #     "reference_xpath": "//*[@id='monitor-bargains']",
    #     "reference": "ТОРГИ"
    # }
    # """New order"""
    # new_order_hover = {
    #     "xpath": "//li[contains(@class,'ant-menu-submenu ant-menu-submenu-vertical')]",
    #     "name": "new_order_hover"
    # }
    # # new_ftl_city_button = {
    # #     "xpath": "//li[@class='ant-menu-item sidebar__dropdown-item ant-menu-item-active']",
    # #     "name": "new_ftl_city_button",
    # #     "reference_xpath": new_order_reference_xpath,
    # #     "reference": "Новый Заказ FTL перевозки"
    # # }
    # new_ftl_city_button = {
    #     "xpath": "//ul[@id='newOrder$Menu']//li[@id='newOrderCity']",
    #     "name": "new_ftl_city_button",
    #     "reference_xpath": new_order_reference_xpath,
    #     "reference": "Новый Заказ FTL перевозки"
    # }
    # # new_ftl_inter_button = {
    # #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'FTL Заказ - междугородний')]",
    # #     "name": "new_ftl_inter_button",
    # #     "reference_xpath": new_order_reference_xpath,
    # #     "reference": "Новый Заказ FTL перевозки"
    # # }
    # new_ftl_inter_button = {
    #     "xpath": "//ul[@id='newOrder$Menu']//li[@id='newOrderIntercity']",
    #     "name": "new_ftl_inter_button",
    #     "reference_xpath": new_order_reference_xpath,
    #     "reference": "Новый Заказ FTL перевозки"
    # }
    # # new_delivery_request_button = {
    # #     "xpath": "//*[@id='cargo-side']",
    # #     "name": "new_delivery_request_button",
    # #     "reference_xpath": "//div[@class='order-form__title']",
    # #     "reference": "Создание Заявки"
    # # }
    # new_delivery_request_button = {
    #     "xpath": "//ul[@id='newOrder$Menu']//li[@id='newRequestCargo']",
    #     "name": "new_delivery_request_button",
    #     "reference_xpath": "//div[@class='order-form__title']",
    #     "reference": "Создание Заявки"
    # }
    # # new_ftl_regular_button = {
    # #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Регулярный рейс')]",
    # #     "name": "new_ftl_regular_button",
    # #     "reference_xpath": new_order_reference_xpath,
    # #     "reference": "Создание шаблона рейса"
    # # }
    # new_ftl_regular_button = {
    #     "xpath": "//ul[@id='newOrder$Menu']//li[@id='newOrderRegular']",
    #     "name": "new_ftl_regular_button",
    #     "reference_xpath": new_order_reference_xpath,
    #     "reference": "Создание шаблона рейса"
    # }
    # # new_loaders_button = {
    # #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'ПРР')]",
    # #     "name": "new_loaders_button",
    # #     "reference_xpath": new_order_reference_xpath,
    # #     "reference": "Новый заказ ПРР"
    # # }
    # new_loaders_button = {
    #     "xpath": "//ul[@id='newOrder$Menu']//li[@id='newOrderLoader']",
    #     "name": "new_loaders_button",
    #     "reference_xpath": new_order_reference_xpath,
    #     "reference": "Новый заказ ПРР"
    # }
    # new_delivery_regular_request_button = {
    #     "xpath": "//ul[@id='newOrder$Menu']//li[@id='newRequestRegular']",
    #     "name": "new_delivery_regular_request_button",
    #     "reference_xpath": "//div[@class='order-form__title']",
    #     "reference": "Создание Шаблона Заявки"
    # }
    #
    # """Requests"""
    # requests_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Заявки']",
    #     "name": "requests_hover"
    # }
    # ftl_active_list_button = {
    #     "xpath": "//li[contains(.,'Активные FTL Заказы')]",
    #     "name": "ftl_active_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Активные заявки"
    # }
    # # cdr_active_list_button = {
    # #     "xpath": "//li[contains(.,'Заявки на доставку Груза (NEW)')]",
    # #     "name": "cdr_active_list_button",
    # #     "reference_xpath": base_reference_xpath,
    # #     "reference": "Заявки на доставку Груза"
    # # }
    # cdr_active_list_button = {
    #     "xpath": "//ul[@id='requests$Menu']//li[@id='requestsLtl']",
    #     "name": "cdr_active_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Заявки на доставку Груза"
    # }
    # delivery_regular_list_button = {
    #     "xpath": "//li[@id='requestsFtlRegular']",
    #     "name": "delivery_regular_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Регулярные FTL Заявки"
    # }
    # # ftl_archive_list_button = {
    # #     "xpath": "//*[@id='requests-side']",
    # #     "name": "ftl_archive_list_button",
    # #     "reference_xpath": base_reference_xpath,
    # #     "reference": "Архив заявок"
    # # }
    # ftl_archive_list_button = {
    #     "xpath": "//li[@id='requestsAll']",
    #     "name": "ftl_archive_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Архив заявок"
    # }
    #
    # """Orders"""
    # order_hover = {
    #     "xpath": "(//li[@role='menuitem']/following-sibling::li)[3]",
    #     "name": "order_hover"
    # }
    # order_hover_lkp = {
    #     "xpath": "(//li[contains(@class,'ant-menu-submenu ant-menu-submenu-vertical')])[2]",
    #     "name": "order_hover"
    # }
    # ftl_list_button = {
    #     "xpath": "//li[contains(.,'FTL рейсы')]",
    #     "name": "ftl_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Рейсы"
    # }
    # # ftl_list_button_lkp = {
    # #     "xpath": "/html/body/div[6]/div/div/ul/li[1]",
    # #     "name": "ftl_list_button_lkp",
    # #     "reference_xpath": base_reference_xpath,
    # #     "reference": "Рейсы"
    # # }
    # ftl_list_button_lkp = {
    #     "xpath": "//ul[@id='orders$Menu']//li[@id='ordersAll']",
    #     "name": "ftl_list_button_lkp",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Рейсы"
    # }
    # auction_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Торги')]",
    #     "name": "auction_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Торги"
    # }
    # deferred_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Отложенные')]",
    #     "name": "deferred_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Отложенные рейсы"
    # }
    # deferred_list_button_lkz = {
    #     "xpath": "//li[contains(.,'Отложенные')]",
    #     "name": "deferred_list_button_lkz",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Отложенные рейсы"
    # }
    # # regular_list_button = {
    # #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Регулярные')]",
    # #     "name": "regular_list_button",
    # #     "reference_xpath": base_reference_xpath,
    # #     "reference": "Регулярные рейсы"
    # # }
    # regular_list_button = {
    #     "xpath": "//li[@id='ordersRegular']",
    #     "name": "regular_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Регулярные рейсы"
    # }
    #
    # """Assignments"""
    # assignments_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Задания']",
    #     "name": "assignments_hover"
    # }
    # tasks_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Задания')]",
    #     "name": "tasks_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Задания"
    # }
    # # cargo_place_list_button = {
    # #     "xpath": "(//li[contains(@class,'ant-menu-item sidebar__dropdown-item')])[2]",
    # #     "name": "cargo_place_list_button",
    # #     "reference_xpath": base_reference_xpath,
    # #     "reference": "Грузоместа"
    # # }
    # cargo_place_list_button = {
    #     "xpath": "//li[@id='assignmentsList']",
    #     "name": "cargo_place_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Грузоместа"
    # }
    # cargo_place_list_button_lke = {
    #     "xpath": "//li[contains(@class,'ant-menu-item sidebar__dropdown-item')]",
    #     "name": "cargo_place_list_button_lke",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Грузоместа"
    # }
    # dispatch_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Отправления')]",
    #     "name": "dispatch_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Отправления"
    # }
    #
    # """Contractor"""
    # contractor_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Контрагенты']",
    #     "name": "contractor_hover"
    # }
    # clients_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Заказчики')]",
    #     "name": "clients_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Список контрагентов"
    # }
    # producers_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Подрядчики')]",
    #     "name": "producers_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Список контрагентов"
    # }
    # insurers_list_button = {
    #     "xpath": "//li[contains(.,'Страховые компании')]",
    #     "name": "insurers_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Страховщики"
    # }
    # insurers_list_button_lke = {
    #     "xpath": "//li[contains(.,'Страховые компании')]",
    #     "name": "insurers_list_button_lke",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Страховщики"
    # }
    #
    # """Registries"""
    # registries_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Реестры']",
    #     "name": "registries_hover"
    # }
    # # registries_hover = {
    # #     "xpath": "//div[@aria-expanded='true']",
    # #     "name": "registries_hover_two"
    # # }
    # registries_hover_old_lke = {
    #     "xpath": "(//div[@class='flexbox size-1 align-right justify-right'])[6]",
    #     "name": "registries_hover_old_lke"
    # }
    # registries_hover_new_lke = {
    #     "xpath": "",
    #     "name": "registries_hover_new_lke"
    # }
    #
    # reg_client_create_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Сформировать')]",
    #     "name": "reg_client_create_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Формирование Реестра для Заказчика"
    # }
    # reg_client_create_list_button_lkp = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Сформировать')]",
    #     "name": "reg_client_create_list_button_lkp",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Формирование реестра"
    # }
    # reg_producer_create_list_button = {
    #     "xpath": "(//li[contains(@class, 'ant-menu-item') and contains(., 'Сформировать')])[2]",
    #     "name": "reg_producer_create_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Формирование Реестра от Подрядчика"
    # }
    # registries_client_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Реестры для Заказчика')]",
    #     "name": "registries_client_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Реестры для заказчика"
    # }
    #
    # registries_list_button_lkp = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Список реестров')]",
    #     "name": "registries_list_button_lkp",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Реестры"
    # }
    #
    # # registries_list_button_lkz = {
    # #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Реестры')]",
    # #     "name": "registries_list_button_lkz",
    # #     "reference_xpath": base_reference_xpath,
    # #     "reference": "Реестры"
    # # }
    # registries_list_button_lkz = {
    #     "xpath": "//li[@id='registriesList']",
    #     "name": "registries_list_button_lkz",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Реестры"
    # }
    # registries_producer_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Реестры от Подрядчика')]",
    #     "name": "registries_producer_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Реестры от подрядчика"
    # }
    #
    # """Documents"""
    # documents_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Документооборот']",
    #     "name": "documents_hover"
    # }
    # # transport_doc_old_list_button = {
    # #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Перевозочные документы')]",
    # #     "name": "transport_doc_old_list_button",
    # #     "reference_xpath": base_reference_xpath,
    # #     "reference": "Перевозочные документы (OLD - Рейсы)"
    # # }
    # transport_doc_old_list_button = {
    #     "xpath": "//li[@id='transportDocumentsOrders']",
    #     "name": "transport_doc_old_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Перевозочные документы (OLD - Рейсы)"
    # }
    # transport_doc_new_list_button = {
    #     "xpath": "//li[@id='transportDocumentsRequests']",
    #     "name": "transport_doc_new_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Перевозочные документы (NEW - Заявки)"
    # }
    # # verification_doc_list_button = {
    # #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Проверка документов')]",
    # #     "name": "verification_doc_list_button",
    # #     "reference_xpath": base_reference_xpath,
    # #     "reference": "Проверка документов"
    # # }
    # verification_doc_list_button = {
    #     "xpath": "//li[@id='documents']",
    #     "name": "verification_doc_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Проверка документов"
    # }
    #
    # """Directories"""
    # directories_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Справочники']",
    #     "name": "directories_hover"
    # }
    # addresses_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Адреса')]",
    #     "name": "addresses_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Адреса"
    # }
    # tariffs_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Тарифы')]",
    #     "name": "tariffs_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Тарифы"
    # }
    # drivers_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Водители')]",
    #     "name": "drivers_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Водители"
    # }
    # transports_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Т/С')]",
    #     "name": "transports_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Транспортные средства"
    # }
    # tractors_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Тягачи')]",
    #     "name": "tractors_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Тягачи"
    # }
    # trailers_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Полуприцепы')]",
    #     "name": "trailers_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Полуприцепы"
    # }
    # loaders_list_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Специалисты')]",
    #     "name": "loaders_list_button",
    #     "reference_xpath": base_reference_xpath,
    #     "reference": "Специалисты"
    # }
    #
    # """Profile"""
    # profile_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Профиль')]",
    #     "name": "profile_button",
    #     "reference_xpath": "//*[@id='main']/div/div[3]/div[2]/div/div[1]/div[1]/h2",
    #     "reference": "Общая информация о профиле"
    # }
    #
    # """Settings"""
    # settings_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Настройки')]",
    #     "name": "settings_button",
    #     "reference_xpath": "//*[@id='main']/div/div[3]/div[2]/div/div[1]/div/div/h1",
    #     "reference": "Настройки"
    # }
    #
    # """References"""
    # instructions_hover = {
    #     "xpath": "//span[@class='route-name no-events' and text()='Справка']",
    #     "name": "instructions_hover"
    # }
    # instructions_client_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Грузовладелец')]",
    #     "name": "instructions_client_button",
    #     "reference_xpath": instructions_reference,
    #     "reference": "Инструкция для грузовладельцев."
    # }
    # instructions_producer_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Перевозчик')]",
    #     "name": "instructions_producer_button",
    #     "reference_xpath": instructions_reference,
    #     "reference": "Инструкция для перевозчиков."
    # }
    # instructions_dispatcher_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Экспедитор')]",
    #     "name": "instructions_dispatcher_button",
    #     "reference_xpath": instructions_reference,
    #     "reference": "Инструкция для экспедиторов."
    # }
    # instructions_app_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'Моб. Приложение')]",
    #     "name": "instructions_app_button",
    #     "reference_xpath": instructions_reference,
    #     "reference": "Инструкция  для МП"
    # }
    # faq_button = {
    #     "xpath": "//li[contains(@class, 'ant-menu-item') and contains(., 'F.A.Q.')]",
    #     "name": "faq_button",
    #     "reference_xpath": instructions_reference,
    #     "reference": "FAQ"
    # }
    #
    # """Exit"""
    # exit_button = {
    #     "xpath": "//a[contains(@class, 'sidebar__list-item') and contains(., 'Выход')]",
    #     "name": "exit_button"
    # }
    # new_cdr_sidebar = {
    #     "xpath": "(//li[contains(@class,'ant-menu-item sidebar__dropdown-item')])[3]",
    #     "name": "new_cdr_sidebar"
    # }
