import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import WebDriverException
from pages.profile_page import Profile, UsersFilter
from tests.base_test import base_test_with_login

role = sys.argv[1]
base, sidebar = base_test_with_login('com', role)
try:
    driver = base.driver
    page = UsersFilter(driver)
    sidebar.click_button(sidebar.profile_button, do_assert=True)
    profile = Profile(driver)
    profile.click_button(profile.users_tab)
    page.enable_user_filters()
    print('INITIAL_RESULTS', len(page.wait_for_user_results()['keys']), flush=True)
    field = page.get_element(page.fio_filter)['element']
    report = '''
      const e = arguments[0]; const r = e.getBoundingClientRect();
      const h = document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);
      return {hit:h===e, hitTag:h?.tagName, hitClass:h?.className,
      inert:!!e.closest('[inert]'), disabled:e.disabled, readonly:e.readOnly,
      visible:!!r.width&&!!r.height, rect:[r.x,r.y,r.width,r.height],
      focus:document.activeElement===e, active:document.activeElement?.className,
      dialog:[...document.querySelectorAll('[role=dialog]')].map(e=>[e.className,e.getClientRects().length]),
      masks:[...document.querySelectorAll('[class*=modal-mask]')].map(e=>[e.className,e.getClientRects().length])};'''
    print('BEFORE', driver.execute_script(report, field), flush=True)
    try:
        field.send_keys('зотов' if role == 'lkp' else '1918')
        print('DIRECT_INPUT_OK', flush=True)
    except WebDriverException as error:
        print('DIRECT_INPUT', type(error).__name__,driver.execute_script(report, field), flush=True)
        field.click()
        print('AFTER_CLICK',driver.execute_script(report, field), flush=True)
        field.send_keys('зотов' if role == 'lkp' else '1918')
        print('CLICK_INPUT_OK', flush=True)
    print('FINAL',driver.execute_script(report, field), flush=True)
finally:
    driver.quit()
