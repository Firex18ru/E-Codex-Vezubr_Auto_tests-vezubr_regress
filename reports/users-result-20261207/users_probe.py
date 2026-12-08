import time
from urllib.parse import urlsplit, parse_qsl

import pytest
from pages.profile_page import UsersFilter

@pytest.fixture(autouse=True)
def observe(monkeypatch):
    previous = None
    failed = []
    original_click = UsersFilter.click_button
    def click(self, locator, *args, **kwargs):
        nonlocal previous
        previous = None
        try:
            return original_click(self, locator, *args, **kwargs)
        except Exception:
            if locator['name'].startswith('subdivision_'):
                print('OPTIONS', self.driver.execute_script("return [...document.querySelectorAll('[role=treeitem] [title]')].filter(e=>e.getClientRects().length).map(e=>e.title).filter(t=>['База','Альфа','Бета'].includes(t))"))
            raise
    def check(self, text, should_exist=True):
        nonlocal previous
        sample = lambda: self.driver.execute_script('''
            const scope = document.querySelector('.profile-view__users');
            return {
                tables: [...scope.querySelectorAll('table')].map(t=>[t.parentElement.className,t.querySelectorAll('tr[data-row-key]').length]),
                rows: [...scope.querySelectorAll('.ant-table-body tr[data-row-key]')].map(r=>r.innerText),
                html: scope.querySelector('.ant-table-body tr[data-row-key]')?.getAttribute('class'),
                requests: performance.getEntriesByType('resource').filter(e=>['xmlhttprequest','fetch'].includes(e.initiatorType)).slice(-4).map(e=>e.name),
                pagination: scope.querySelector('.ant-pagination')?.innerText,
                current: location.search,
                cells: [...(scope.querySelector('.ant-table-body tr[data-row-key]')?.cells || [])].map(c=>c.className),
                empty: !!scope.querySelector('.ant-table-placeholder'),
            };''')
        if previous is None:
            first = sample()
            time.sleep(2)
            previous = sample()
            def urls(s):
                return [(urlsplit(u).path, sorted(k for k,v in parse_qsl(urlsplit(u).query))) for u in s['requests']]
            print('RESULT', previous['tables'], previous['html'], 'page', repr(previous['pagination']), 'empty', previous['empty'], 'changed', first['rows'] != previous['rows'], 'query keys', [k for k,v in parse_qsl(previous['current'].lstrip('?'))], 'cells', previous['cells'], 'requests', urls(first), urls(previous))
        found = any(text in row for row in previous['rows'])
        print('CHECK', should_exist, found, text)
        if found != should_exist:
            failed.append(text)
    original_input = UsersFilter.input_in_field
    original_dropdown = UsersFilter.dropdown_without_input
    def on_input(self, *args, **kwargs):
        nonlocal previous
        previous = None
        return original_input(self, *args, **kwargs)
    def on_dropdown(self, *args, **kwargs):
        nonlocal previous
        previous = None
        return original_dropdown(self, *args, **kwargs)
    monkeypatch.setattr(UsersFilter, 'click_button', click)
    monkeypatch.setattr(UsersFilter, 'input_in_field', on_input)
    monkeypatch.setattr(UsersFilter, 'dropdown_without_input', on_dropdown)
    monkeypatch.setattr(UsersFilter, 'verify_text_on_page', check)
    yield
    pytest.fail(f'Diagnostic only, {len(failed)} mismatches')

