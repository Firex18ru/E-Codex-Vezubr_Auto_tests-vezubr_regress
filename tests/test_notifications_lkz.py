import allure
import pytest
from pages.notifications_page import Notification
from pages.settings_page import Settings

@allure.story("Extended path test")
@allure.feature('Уведомления')
@allure.description('ЛКЗ. Установка уведомлений')
@pytest.mark.parametrize('base_fixture', ['lkz'], indirect=True)  # Параметризация роли
def test_notification_field_lkz(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # переход в раздел 'Настройки'
    sidebar.click_button(sidebar.settings_button, do_assert=True)

    notification = Settings(base.driver)
    # переход в таб 'Настройки уведомлений'
    notification.click_button(notification.notifications_field_tab)
    add = Notification(base.driver)

    # настройка уведомлений по смс
    add.click_setting(add.click_sms)
    add.select_setting(add.day_to_allowed, option_text="Только по рабочим дням")
    add.save_and_verify_settings()
    add.select_setting(add.day_to_allowed, option_text="Никогда")
    add.save_and_verify_settings()

    # настройка уведомлений по рейсам
    add.select_setting(add.send_notification, option_text="По всем Рейсам")

    # установка уведомлений в блоке 'Подбор'
    add.select_setting(add.driver_search_mail, option_text="15 мин")
    add.select_setting(add.min_cost_mail, option_text="уведомлять")
    add.select_setting(add.executor_add_mail, option_text="уведомлять")
    add.select_setting(add.ts_not_assigned, option_text="Каждый час")
    add.select_setting(add.driver_ts_replacement, option_text="уведомлять")

    add.select_setting(add.driver_search_monitor, option_text="15 мин")
    add.select_setting(add.driver_search_sms, option_text="15 мин")
    add.select_setting(add.min_cost_monitor, option_text="уведомлять")
    add.select_setting(add.executor_add_monitor, option_text="уведомлять")
    add.select_setting(add.ts_not_assigned_monitor, option_text="Каждые 2 часа")
    add.select_setting(add.driver_ts_replacement_monitor, option_text="уведомлять")
    add.select_setting(add.min_cost_sms, option_text="уведомлять")
    add.select_setting(add.executor_add_sms, option_text="уведомлять")

    add.select_setting_with_arrows(add.ts_not_assigned_sms, arrow_presses=4)
    add.select_setting_with_arrows(add.driver_ts_replacement_sms, arrow_presses=1)
    add.select_setting_with_arrows(add.not_started_mail, arrow_presses=4)
    add.select_setting_with_arrows(add.not_started_monitor, arrow_presses=7)
    add.select_setting_with_arrows(add.not_started_sms, arrow_presses=8)

    add.select_setting_with_arrows(add.cancelled_contractor_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.cancelled_contractor_monitor, arrow_presses=1)
    add.select_setting_with_arrows(add.cancelled_contractor_sms, arrow_presses=1)

    add.select_setting_with_arrows(add.cancelled_owner_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.cancelled_owner_monitor, arrow_presses=1)
    add.select_setting_with_arrows(add.cancelled_owner_sms, arrow_presses=1)

    # установка уведомлений в блоке 'Исполнение'
    add.select_setting_with_arrows(add.late_arrival_mail, arrow_presses=12)
    add.select_setting_with_arrows(add.late_arrival_monitor, arrow_presses=13)
    add.select_setting_with_arrows(add.late_arrival_sms, arrow_presses=7)

    add.select_setting_with_arrows(add.arrived_mail, arrow_presses=9)
    add.select_setting_with_arrows(add.arrived_monitor, arrow_presses=10)
    add.select_setting_with_arrows(add.arrived_sms, arrow_presses=4)

    add.select_setting_with_arrows(add.loading_begun_mail, arrow_presses=5)
    add.select_setting_with_arrows(add.loading_begun_monitor, arrow_presses=6)
    add.select_setting_with_arrows(add.loading_begun_sms, arrow_presses=8)

    add.select_setting_with_arrows(add.loading_completed_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.loading_completed_monitor, arrow_presses=2)
    add.select_setting_with_arrows(add.loading_completed_sms, arrow_presses=3)

    add.select_setting_with_arrows(add.documents_received_mail, arrow_presses=16)
    add.select_setting_with_arrows(add.documents_received_monitor, arrow_presses=17)
    add.select_setting_with_arrows(add.documents_received_sms, arrow_presses=18)

    add.select_setting_with_arrows(add.flight_over_mail, arrow_presses=5)
    add.select_setting_with_arrows(add.flight_over_monitor, arrow_presses=10)
    add.select_setting_with_arrows(add.flight_over_sms, arrow_presses=15)

    # установка уведомлений в блоке 'Проверка'
    add.select_setting_with_arrows(add.flight_confirmation_mail, arrow_presses=2)
    add.select_setting_with_arrows(add.flight_confirmation_monitor, arrow_presses=3)
    add.select_setting_with_arrows(add.flight_confirmation_sms, arrow_presses=8)

    add.select_setting_with_arrows(add.register_confirmation_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.register_confirmation_monitor, arrow_presses=4)
    add.select_setting_with_arrows(add.register_confirmation_sms, arrow_presses=14)

    add.select_setting_with_arrows(add.registry_not_confirmed_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.registry_not_confirmed_monitor, arrow_presses=4)
    add.select_setting_with_arrows(add.registry_not_confirmed_sms, arrow_presses=14)

    # установка уведомлений в блоке 'Мобильное приложение'
    add.select_setting_with_arrows(add.critical_charge_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.critical_charge_monitor, arrow_presses=1)
    add.select_setting_with_arrows(add.critical_charge_sms, arrow_presses=1)

    add.select_setting_with_arrows(add.no_connection_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.no_connection_monitor, arrow_presses=1)
    add.select_setting_with_arrows(add.no_connection_sms, arrow_presses=1)

    # установка уведомлений в блоке 'Грузоместа'
    add.select_setting_with_arrows(add.cargo_not_accepted_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.cargo_not_accepted_monitor, arrow_presses=1)
    add.select_setting_with_arrows(add.cargo_not_accepted_sms, arrow_presses=1)

    add.select_setting_with_arrows(add.address_missing_mail, arrow_presses=1)
    add.select_setting_with_arrows(add.address_missing_monitor, arrow_presses=1)
    add.select_setting_with_arrows(add.address_missing_sms, arrow_presses=1)

    add.save_and_verify_settings()

    # Сброс уведомлений по СМС
    add.reset_sms_settings()
    add.save_and_verify_settings()
