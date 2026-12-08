import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from selenium.webdriver.support.ui import WebDriverWait
from pages.profile_page import Profile
from pages.user_add_page import User
from pages.contractor_list_page import ContractorList
from pages.filters_gm_lkz_lke_page import GmFilters
from tests.base_test import base_test_with_login

mode = sys.argv[1]
base, sidebar = base_test_with_login('com', 'lkz')
d = base.driver
wait = WebDriverWait(d, 12)
def result(scope, refs, before=None):
    return wait.until(lambda driver: driver.execute_script(r"""
        const root = document.querySelector(arguments[0]);
        if (!root || root.querySelector('.ant-spin-spinning')) return null;
        const rows = [...root.querySelectorAll('tbody tr')].filter(r=>r.getClientRects().length && r.cells.length > 1);
        const keys = rows.map(r=>r.dataset.rowKey || r.cells[1].innerText);
        if (!keys.length && !root.querySelector('.empty-container,.ant-table-placeholder')) return null;
        if (JSON.stringify(keys)===JSON.stringify(arguments[2])) return null;
        return {root: root.querySelector('tbody')?.closest('table')?.parentElement?.className, keys, headers:[...root.querySelectorAll('thead th')].map(e=>e.innerText),
          page: root.querySelector('.ant-pagination')?.innerText,
          matches: rows.flatMap(r=>[...r.cells].flatMap((c,i)=>arguments[1].flatMap(t=>c.innerText.includes(t)?[[r.dataset.rowKey,i,t,c.innerText.trim()===t, arguments[0]==='.ant-modal-body' && /^\d{10,12}$/.test(c.innerText.trim()) ? c.innerText.trim() : null, arguments[0]!=='.ant-modal-body' && i===1 && c.innerText.trim()===t ? [r.cells[2]?.innerText,/ВЛК/i.test(r.cells[11]?.innerText),/МРМ/i.test(r.cells[13]?.innerText)] : null]]:[])))};
    """, scope, refs, before))
def show(label, r):
    print(label, {k:v for k,v in r.items() if k != 'keys'}, 'rows', len(r['keys']), flush=True)
try:
    if mode == 'shipment':
        sidebar.move_and_click(move_to=sidebar.assignments_hover, click_to=sidebar.tasks_list_button)
        p = GmFilters(d)
        p.dropdown_without_input(p.required_search_by_date, 'За все время')
        scope = '.dashboard-content'
        probes = [(p.dep_external_id,'ВЛК',['2439','2946','Очень важное','567567']), (p.arr_external_id,'МРМ',['86412987','Очень важное','567567'])]
    else:
        sidebar.click_button(sidebar.profile_button, do_assert=True)
        p = Profile(d)
        p.click_button(p.users_tab)
        p.click_button(p.user_link, wait='form')
        user = User(d)
        user.click_button(user.add_responsible_button, wait='lst')
        user.click_button(user.producer_tab, wait='lst')
        scope = '.ant-modal-body'
        p = ContractorList(d)
        probes = [(p.contractor_inn,'68',['6883106209','Auto LKP','5178860124','Перевозчик']), (p.contractor_name,'перевоз',['Перевозчик','2893','60124','06209'])]
    for field, query, refs in probes:
        before = result(scope, refs)
        show('before '+query, before)
        p.input_in_field(field, query)
        matched = result(scope, refs, before['keys'])
        show('filtered '+query, matched)
        if mode == 'responsible' and query == '68':
            print("OUTSIDE DIALOG", d.execute_script("""
                return [...document.querySelectorAll('option, li, span, td, label, [title], [value]')]
                  .filter(e=>!e.closest('.ant-modal-body') &&
                    (e.textContent.trim()==='Перевозчик' || e.title==='Перевозчик' || e.value==='Перевозчик'))
                  .slice(0,8).map(e=>[e.tagName,e.className,e.getClientRects().length > 0]);
            """), flush=True)
        p.backspace_and_input(field, '')
        show('reset '+query, result(scope, refs, matched['keys']))
    if mode == 'responsible':
        p.click_button(p.cancel_button)
finally:
    d.quit()




