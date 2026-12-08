import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from selenium.webdriver.support.ui import WebDriverWait
from pages.profile_page import Profile, UsersFilter
from tests.base_test import base_test_with_login

role = sys.argv[1]
checks = list(dict.fromkeys(re.findall(r'verify_text_on_page\(text="([^"]+)"', Path(f'tests/test_filter_{role}.py').read_text(encoding='utf-8').split(f'def test_filter_users_{role}')[1].split('\n@')[0])))
base, sidebar = base_test_with_login('com', role)
try:
    driver = base.driver
    page = UsersFilter(driver)
    sidebar.click_button(sidebar.profile_button, do_assert=True)
    profile = Profile(driver)
    profile.click_button(profile.users_tab)
    page.click_button(page.reset_users_filter)
    page.click_button(page.additional_filters)
    page.click_button(page.default_filters)
    for locator in [page.first_add_filter, page.second_add_filter, page.third_add_filter, page.apply_add_filter]:
        page.click_button(locator)
    WebDriverWait(driver, 10).until(lambda d: d.execute_script("return !!document.querySelector('.ant-table-body tr[data-row-key]')"))
    report = '''
        const root = document.querySelector('.profile-view__users');
        const rows = [...root.querySelectorAll('.ant-table-body tr[data-row-key]')];
        const headings = [...root.querySelectorAll('.ant-table-header:first-child th')].map(h=>h.innerText.trim());
        const roleIndex = headings.findIndex(h=>h==='Роль');
        return {
          n: rows.length,
          headings, roleCell: roleIndex<0 ? [] : [...new Set(rows.map(r=>r.cells[roleIndex]?.innerText.trim()))],
          matches: arguments[0].filter(t=>rows.some(r=>r.innerText.includes(t))),
          samples: rows.flatMap(r=>[...r.cells].map(c=>c.innerText.trim()).filter(t=> /^e20\\d{12}@mail\\.ru$/i.test(t))).slice(0,3),
          empty: rows.length ? [] : [...root.children].map(c=>[c.tagName,c.className,c.textContent.trim().slice(0,100)]),
          page: root.querySelector('.ant-pagination')?.innerText,
        };'''
    def probe(label, action, reset=True):
        if reset:
            page.click_button(page.reset_users_filter)
            time.sleep(.9)
        driver.execute_script('performance.clearResourceTimings()')
        action()
        WebDriverWait(driver, 10).until(lambda d: d.execute_script("return performance.getEntriesByType('resource').some(e=>new URL(e.name).pathname==='/v1/api/contractor/employees')"))
        time.sleep(.45)
        print('PROBE', label, driver.execute_script(report, checks), flush=True)
    lookups = ['zotov'] if role=='lkp' else ['e20251126193432']
    for value in lookups:
        probe(value, lambda: page.input_in_field(page.email_filter, value))
    if role=='lkp':
        def role_option(option):
            page.click_button(page.role_filter)
            page.click_button(option)
        probe('office', lambda: role_option(page.office_worker_role))
        probe('dispatcher', lambda: role_option(page.dispatcher_role))
        def unit():
            page.click_button(page.subdivision_filter)
            page.click_button(page.subdivision_lkp)
        probe('base', unit)
        probe('user page 1', lambda: page.dropdown_without_input(page.type_filter, 'Пользователь'))
        next_page = {'css': '.profile-view__users .ant-pagination-next:not(.ant-pagination-disabled) a', 'name': 'users_next_page'}
        probe('user page 2', lambda: page.click_button(next_page), reset=False)
finally:
    driver.quit()

