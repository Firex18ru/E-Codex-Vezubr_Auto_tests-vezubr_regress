import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from selenium.webdriver.common.by import By
from pages.profile_page import Profile, UsersFilter
from tests.base_test import base_test_with_login
base, sidebar = base_test_with_login('com', 'lke')
try:
    d = base.driver
    p = UsersFilter(d)
    sidebar.click_button(sidebar.profile_button, do_assert=True)
    profile = Profile(d)
    profile.click_button(profile.users_tab)
    p.enable_user_filters(include_groups=True)
    p.wait_for_user_results()
    p.click_button(p.subdivision_filter)
    print("OPTIONS", [e.get_attribute("title") for e in d.find_elements(By.XPATH, "//span[@title]") if e.is_displayed() and ("AUTO_" in e.get_attribute("title") or "подразделение" in e.get_attribute("title"))], flush=True)
    src = Path('tests/test_filter_lke.py').read_text(encoding='utf-8')
    import re
    refs = re.findall(r'verify_text_on_page\(text="([^"]+)"', src.split('Проверка фильтра \'Подразделение\'')[1].split('Проверка фильтра \'Группы\'')[0])
    option = d.find_element(By.XPATH, "//span[@title='AUTO_math']")
    print("OPTIONS COUNT", d.execute_script("return [...arguments[0].closest('.ant-select-dropdown').querySelectorAll('[title]')].filter(e=>e.getClientRects().length).length", option), flush=True)
    for unit in ('AUTO_Test', 'AUTO_math'):
        if unit == 'AUTO_math':
            p.click_button(p.subdivision_filter)
        before = p.wait_for_user_results()
        p.click_button({"xpath": f"//span[@title='{unit}']//span[1]", "name": unit})
        result = p.wait_for_user_results(before["keys"])
        counts = len(result["texts"])
        matches = [ref for ref in refs if any(ref in row for row in result["texts"])]
        print("UNIT", unit, "ROWS", counts, "NEXT", result["hasNextPage"], "OLD REFS", matches, "TEST REFS", [(key, re.findall(r'e20\d{12}|(?:\d{3}-\d{2}-\d{2})', row)) for key,row in zip(result["keys"],result["texts"]) if re.search(r'e20\d{12}', row)], flush=True)
        p.click_button(p.reset_users_filter)
        p.wait_for_user_results(result["keys"])
    refs.extend(['e20250526230941'])
    for ref in refs:
        before = p.wait_for_user_results()
        if ref.startswith('e'):
            p.input_in_field(p.email_filter, ref)
        else:
            p.input_in_field(p.phone_filter, ref.replace('-', ''))
        r = p.wait_for_user_results(before["keys"])
        print("INDEPENDENT", ref, [key for key,row in zip(r["keys"],r["texts"]) if ref in row], flush=True)
        p.click_button(p.reset_users_filter)
        p.wait_for_user_results(r["keys"])
finally:
    d.quit()


