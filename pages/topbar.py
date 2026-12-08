from base.base_class import Base
from pages.sidebar import SideBar


_TOP_MENU = "//header[contains(@class,'top-nav')]//div[contains(@class,'top-nav__center')]//div[@class='nav-group']"


def _menu_tab(title):
    return {
        "name": title,
        "xpath": f"{_TOP_MENU}/a[span[contains(@class,'nav-title') and normalize-space()='{title}']]",
    }


def _menu_item(tab, item):
    return {**item, "xpath": f"{tab['xpath']}{item['xpath']}"}


class TopBar(Base):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    def open_menu_item(self, tab, item):
        self.click_button(tab)
        self.click_button(item, do_assert=True)

    """Delivery Monitor"""
    delivery_monitor_button = _menu_tab("МОНИТОРИНГ FTL ЗАЯВОК")

    """New Requests"""
    new_order_hover = {
        "xpath": "//body/div[@id='main']/div[contains(@class,'dashboard')]/header[contains(@class,'flexbox top-nav')]/div[contains(@class,'flexbox size-1 top-nav__center justify-right')]/div[contains(@class,'top-nav__center-wrapper')]/div[contains(@class,'nav-group')]/a[1]",
        "name": "new_order_hover"
    }
    new_delivery_request_button = {
        "xpath": "//span[contains(@class,'text-big close-menu')][contains(text(),'Заявка на доставку груза')]",
        "name": "new_delivery_request_button",
        "reference_xpath": "//div[@class='order-form__title']",
        "reference": "Создание Заявки"
    }

    """Requests"""
    requests_hover = _menu_tab("ЗАЯВКИ")
    cdr_active_list_button = _menu_item(
        requests_hover, {**SideBar.cdr_active_list_button, "xpath": "//li[@id='requestsLtl']"}
    )

    """Assignments"""
    assignments_hover = {
        "xpath": "//header[contains(@class,'flexbox top-nav')]//a[4]",
        "name": "assignments_hover"
    }
    assignments_hover_lkz = _menu_tab("ЗАДАНИЯ")
    tasks_list_button = _menu_item(
        assignments_hover_lkz, {**SideBar.tasks_list_button, "xpath": "//li[@id='tasksList']"}
    )

    """Contractor"""
    contractor_hover = _menu_tab("КОНТРАГЕНТЫ")
    clients_list_button = _menu_item(
        contractor_hover, {**SideBar.clients_list_button, "xpath": "//li[@id='clients']"}
    )

    """Documents"""
    documents_hover = _menu_tab("ДОКУМЕНТЫ ЭПД")
    ezz_list_button = _menu_item(documents_hover, SideBar.ezz_list_button)
    registries_hover = _menu_tab("РЕЕСТРЫ")
    registries_client_list_button = _menu_item(registries_hover, SideBar.registries_client_list_button)

    """Directories"""
    directories_hover = _menu_tab("СПРАВОЧНИКИ")
    addresses_list_button = _menu_item(
        directories_hover, {**SideBar.addresses_list_button, "xpath": "//li[@id='addresses']"}
    )

    """Orders (OLD)"""
    orders_old_hover = {
        "xpath": "//body/div[@id='main']/div[@class='dashboard']/header[@class='flexbox top-nav']/div[@class='flexbox size-1 top-nav__center justify-right']/div[1]/div[1]/a[1]",
        "name": "orders_old_hover"
    }
    ftl_active_list_button = {
        "xpath": "//span[contains(text(),'Активные FTL Заказы (OLD)')]",
        "name": "ftl_active_list_button",
        "reference_xpath": "//h2[contains(text(),'Активные заявки')]",
        "reference": "Активные заявки"
    }

    """Profile"""
    profile_button = {
        "xpath": "//body/div[@id='main']/div[@class='dashboard']/header[@class='flexbox top-nav']/div[@class='flexbox size-1 top-nav__center justify-right']/div[1]/div[1]/a[2]",
        "name": "profile_button",
        "reference_xpath": "//h2[contains(text(),'Общая информация о профиле')]",
        "reference": "Общая информация о профиле"
    }

    """Settings"""
    settings_button = {
        "xpath": "//body/div[@id='main']/div[@class='dashboard']/header[@class='flexbox top-nav']/div[@class='flexbox size-1 top-nav__center justify-right']/div[1]/div[1]/a[3]",
        "name": "settings_button",
        "reference_xpath": "//h1[contains(text(),'Настройки')]",
        "reference": "Настройки"
    }


    """References"""
    instructions_hover = {
        "xpath": "//button[@aria-label='Инструкции']",
        "name": "instructions_hover"
    }
    instructions_client_button = {
        "xpath": "//span[@class='text-big close-menu'][contains(text(),'Грузовладелец')]",
        "name": "instructions_client_button",
        # "reference_xpath": instructions_reference,
        # "reference": "Инструкция для грузовладельцев."
    }
    instructions_producer_button = {
        "xpath": "//span[@class='text-big close-menu'][contains(text(),'Перевозчик')]",
        "name": "instructions_producer_button",
        # "reference_xpath": instructions_reference,
        # "reference": "Инструкция для перевозчиков."
    }
    instructions_dispatcher_button = {
        "xpath": "//span[@class='text-big close-menu'][contains(text(),'Экспедитор')]",
        "name": "instructions_dispatcher_button",
        # "reference_xpath": instructions_reference,
        # "reference": "Инструкция для экспедиторов."
    }
    instructions_app_button = {
        "xpath": "//span[@class='text-big close-menu'][contains(text(),'Моб. Приложение')]",
        "name": "instructions_app_button",
        # "reference_xpath": instructions_reference,
        # "reference": "Инструкция  для МП"
    }
    faq_button = {
        "xpath": "//span[@class='text-big close-menu'][normalize-space()='F.A.Q.']",
        "name": "faq_button",
        # "reference_xpath": instructions_reference,
        # "reference": "FAQ"
    }
    registration_EPD = {
        "xpath": "//span[@class='text-big close-menu'][contains(text(),'Регистрация в ЭПД')]",
        "name": "registration_EPD",
        # "reference_xpath": instructions_reference,
        # "reference": "Регистрация в ЭПД"
    }
    working_EPD = {
        "xpath": "//span[@class='text-big close-menu'][contains(text(),'Работа с ЭПД')]",
        "name": "working_EPD",
        # "reference_xpath": instructions_reference,
        # "reference": "Работа с ЭПД"
    }

    """Technical Support"""
    technical_support_hover = {
        "xpath": "//button[@aria-label='Техподдержка']",
        "name": "technical_support_hover"
    }
    create_appeal = {
        "xpath": "//span[contains(text(),'Создать обращение')]",
        "name": "create_appeal"
    }
    chat_bot = {
        "xpath": "//span[contains(text(),'Telegram чат-бот')]",
        "name": "chat_bot"
    }


