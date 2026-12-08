import allure
import pytest
import time
from pages.agreement_page import Agreement
from pages.clients_list_page import ClientsList
from pages.contractor_page import Contractor
from pages.extra_agreement_add_page import ExtraAgreementAdd


@allure.story("Critical path test")
@allure.feature('Создание ДУ')
@allure.description('ЛКП. Тест создания ДУ с ГВ: номер - №-timestamp, срок - с Сегодня по 40 год, '
                    'коммент - ДУ создано автотестом')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_extra_agreements_client_add_lkp(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture
    
    # Переход к списку клиентов
    sidebar.move_and_click(move_to=sidebar.contractor_hover, click_to=sidebar.clients_list_button,
                           do_assert=True, wait="lst")
    
    client_list = ClientsList(base.driver)
    # Клик по ИНН контрагента
    client_list.click_button(client_list.contractor_inn, wait="lst")
    
    contractor = Contractor(base.driver)
    # Переход на вкладку договоров
    contractor.click_button(contractor.agreements_link, wait="form")
    
    agreement = Agreement(base.driver)
    # Переход на вкладку дополнительных соглашений
    agreement.click_button(agreement.extra_agreement_tab)
    # Клик по кнопке добавления дополнительного соглашения
    agreement.click_button(agreement.add_extra_agr_button)
    
    add_extra = ExtraAgreementAdd(base.driver)
    # Заполнение формы дополнительного соглашения
    extra_agr_number = add_extra.add_base_extra_agreements()
    # Клик по кнопке "Назначить позже"
    add_extra.click_button(add_extra.appoint_later_button, do_assert=True)
    # Клик по кнопке подтверждения добавления дополнительного соглашения
    add_extra.click_button(add_extra.confirm_add_button, wait="form")
    
    # Переход на вкладку дополнительных соглашений
    agreement.click_button(agreement.extra_agreement_tab)
    # Клик по кнопке удаления ДУ
    agreement.open_delete_extra_agreement(extra_agr_number)
    # Клик по кнопке подтверждения удаления ДУ
    agreement.click_button(agreement.yes_button, wait_type='visible')
    time.sleep(1)
    # Проверка отсутствия удаленного ДУ
    agreement.refresh_page()
    time.sleep(4)
    agreement.verify_text_on_page(extra_agr_number, should_exist=False)
    time.sleep(1)
    add_extra.dropdown_without_input(add_extra.filter_du, option_text='Удаленные')
    time.sleep(2)
    agreement.verify_text_on_page(extra_agr_number, should_exist=True)
    # Конец теста
