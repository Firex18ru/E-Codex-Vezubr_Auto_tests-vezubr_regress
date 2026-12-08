import json

import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

from pages.profile_page import Profile
from pages.user_add_page import User


@pytest.mark.parametrize("base_fixture", ["lke"], indirect=True)
def test_contractor_table(base_fixture):
    base, sidebar = base_fixture
    sidebar.click_button(sidebar.profile_button, do_assert=True)
    profile = Profile(base.driver)
    profile.click_button(profile.users_tab, do_assert=True)
    profile.input_in_field(profile.surname_filter, "Ф-20250118173213")
    profile.click_button({
        "name": "test user",
        "xpath": "//a[@href='/profile/users/10410']",
    })
    user = User(base.driver)
    user.click_button(user.add_responsible_button)
    user.click_button(user.producer_tab, wait="lst")
    for query, locator in (("Auto LKP", user.filter_company), ("6883106209", {
        "name": "ИНН",
        "xpath": "//input[@placeholder='ИНН']",
    })):
        if query:
            user.input_in_field(locator, query)
            try:
                WebDriverWait(base.driver, 8).until(lambda driver: driver.execute_script(
                    "return [...document.querySelectorAll('td')]"
                    ".some(td => td.offsetWidth && ['Auto LKP', '6883106209'].includes(td.innerText.trim()))"
                ))
            except TimeoutException:
                pass
        details = base.driver.execute_script("""
        const tab = [...document.querySelectorAll('a')]
            .find(el => el.innerText.trim() === 'Подрядчики');
        const modal = tab?.closest('[role=dialog],.ant-modal,.modal') || document;
        const summarize = (container) => [...container.querySelectorAll('tbody tr')]
            .filter(tr => tr.offsetWidth)
            .map(tr => ({
                key: tr.getAttribute('data-row-key') === '2449',
                target: [...tr.cells].some(td => td.innerText.trim() === 'Auto LKP'),
                inn: [...tr.cells].some(td => td.innerText.trim() === '6883106209'),
                empty: tr.innerText.includes('Нет данных'),
                checkboxes: [...tr.querySelectorAll('input[type=checkbox]')]
                    .map(el => ({checked: el.checked, disabled: el.disabled,
                                 labelClass: el.closest('label')?.className})),
            }));
        return {
            ancestors: [tab?.parentElement, tab?.parentElement.parentElement,
                tab?.parentElement.parentElement.parentElement].map(el => el?.className),
            inputs: [...modal.querySelectorAll('input.ant-input')]
                .filter(el => el.offsetWidth && !el.disabled)
                .map(el => [el.getAttribute('placeholder'), el.id, el.name,
                    el.parentElement.parentElement.innerText.trim() === 'Наименование клиента',
                    el.value === 'Auto LKP']),
            tables: summarize(modal).filter(row => row.target || row.inn || row.key).slice(0, 5),
            selectableRows: summarize(modal).filter(row => row.checkboxes.length).length,
            oldMatches: document.evaluate(arguments[0], document, null,
                XPathResult.ORDERED_NODE_SNAPSHOT_TYPE, null).snapshotLength,
        };
        """, user.first_producer_on_checkbox["xpath"])
        print(query or "unfiltered", json.dumps(details, ensure_ascii=False))
        field = user.get_element(locator)["element"]
        field.send_keys(Keys.CONTROL, "a")
        field.send_keys(Keys.BACKSPACE)

    user.click_button({"name": "Отмена", "xpath": "//button[normalize-space(.)='Отмена']"})
    user.dropdown_without_input(user.contractor_role_select, option_text="Подрядчик")
    print("assigned", base.driver.execute_script("""
        return [...document.querySelectorAll('td')].filter(td => td.offsetWidth &&
            ['Auto LKP', '6883106209'].includes(td.innerText.trim())).length;
    """))
    sidebar.move_and_click(move_to=sidebar.contractor_hover, click_to=sidebar.producers_list_button,
                           do_assert=True, wait="lst")
    from pages.filter_page import Contractors
    from pages.producers_list_page import ProducersList
    contractors = Contractors(base.driver)
    contractors.input_in_field(contractors.contractor_name, "Auto LKP")
    print("directory", ProducersList(base.driver).get_element(
        ProducersList.first_producer, wait_type="visible")["element"].is_displayed())
