import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from tests.base_test import base_test_with_login
from pages.filter_directory_page import Filter, Manual

os.environ.update(HEADLESS="false", USE_SELENOID="false")
role = sys.argv[1]
folder = Path(__file__).resolve().parent
def snapshot(page, name, needle, field=None):
    data = page.driver.execute_script("""
        const needle = arguments[0];
        const rows = [...document.querySelectorAll('tr[data-row-key]')].filter(row => row.getClientRects().length);
        const headers = [...document.querySelectorAll('thead th')].map(e => e.innerText.trim());
        const selections = [...document.querySelectorAll('.ant-select-selection-selected-value,.ant-select-selection__choice__content')].map(e => e.textContent.trim()).filter(value => /Активный|еактивный|е активный/.test(value));
        const options = [...document.querySelectorAll('.ant-select-tree-node-content-wrapper[title]')].filter(e => e.getClientRects().length).map(e => e.title);
        const structure = [...document.querySelectorAll('table')].slice(0,4).map(table => ({
            heads: table.querySelectorAll('thead th').length,
            body: table.querySelectorAll('tbody tr[data-row-key]').length,
            status: [...table.querySelectorAll('th')].filter(cell => cell.innerText.trim() === 'Статус в рейсе').map(cell => ({visible:cell.innerText.trim(), raw:cell.textContent.trim(), index:cell.cellIndex})),
            matchingBody: [...table.querySelectorAll('tr[data-row-key]')].filter(row => [...row.cells].some(cell => cell.innerText.trim() === needle)).slice(0,2).map(row => [...row.cells].map(cell => ({hasNeedle:cell.innerText.trim() === needle, rawMatches:cell.textContent.trim() === needle})))
        }));
        const columns = headers.map((label, index) => [label,index]).filter(([label]) => /Статус|Тип автоперевозки|Тип Кузова|^Марка$/.test(label));
        const matched = rows.filter(row => [...row.cells].some(cell => cell.innerText.trim() === needle));
        return {
            rows: rows.length, matches: matched.length, structure, selections, options, emptyVisible: Array.from(document.querySelectorAll('.ant-table-placeholder')).some(e => e.getClientRects().length),
            distribution: Object.fromEntries(columns.map(([key,i]) => [key, [...new Set(rows.map(row => row.cells[i]?.innerText.trim()))]])),
            matchedColumns: matched.map(row => Object.fromEntries(columns.map(([label,i]) => [label,row.cells[i]?.innerText.trim()]))),
            contractorIsTest: matched.map(row => row.cells[headers.indexOf('Подрядчик')]?.innerText.trim() === 'Auto LKE'),
            inputs:[...document.querySelectorAll('form input:not([type=hidden])')].filter(e => e.getClientRects().length).slice(0,20).map(e => ({
              id:e.id, placeholder:e.placeholder, label:e.closest('.ant-form-item')?.querySelector('label')?.textContent,
              testValue:['WAHATRACK','Auto LKE','АВТО111','Булков',needle].includes(e.value) ? e.value : Boolean(e.value)
            }))
        }
    """, needle)
    if field:
        el = page.get_element(field)['element']
        data['locator'] = {'id':el.get_attribute('id'),'placeholder':el.get_attribute('placeholder')}
    with (folder / f'probe-{role}.jsonl').open('a', encoding='utf-8') as log:
        log.write(json.dumps({'step':name,'needle':needle,**data}, ensure_ascii=False)+'\n')

def search(page, field, query):
    since = page.driver.execute_script('return performance.now()')
    page.backspace_and_input(field, query)
    wait_for_response(page, since)

def select(page, field, option):
    since = page.driver.execute_script('return performance.now()')
    page.dropdown_without_input(field, option)
    wait_for_response(page, since)

def wait_for_response(page, since):
    try:
        WebDriverWait(page.driver, 8).until(lambda driver: driver.execute_script("""
            return performance.getEntriesByType('resource').some(e => e.startTime >= arguments[0] &&
              ['fetch','xmlhttprequest'].includes(e.initiatorType) &&
              /\\/(driver|tractor|trailer|tariff|transport)\\//.test(new URL(e.name).pathname))
        """, since))
    except TimeoutException:
        pass

def open_page(base, sidebar, menu, cls):
    base.move_and_click(move_to=sidebar.directories_hover, click_to=getattr(sidebar, menu), do_assert=True, wait='lst')
    return cls(base.driver)

base, sidebar = base_test_with_login('com', role.split('-')[0])
try:
    if role == 'lke':
        page = open_page(base, sidebar, 'tractors_list_button', Filter)
        search(page, page.number_of_tractor, 'WAHATRACK')
        snapshot(page, 'госномер', 'WAHATRACK', page.number_of_tractor)
        search(page, page.contractor_tractor, 'Auto LKE')
        snapshot(page, 'госномер и подрядчик', 'WAHATRACK', page.contractor_tractor)
        page = open_page(base, sidebar, 'trailers_list_button', Filter)
        search(page, page.number_of_trailer, 'АВТО111')
        snapshot(page, 'полуприцеп', 'АВТО111', page.number_of_trailer)
        page = open_page(base, sidebar, 'drivers_list_button', Filter)
        page.move_to_element(page.flight_status)
        page.click_on_the_cross(page.cross_status_in_flight)
        search(page, page.surname_driver, 'Булков')
        snapshot(page, 'водитель', 'Булков', page.surname_driver)
        search(page, page.surname_driver, '')
        page.dropdown_without_input(page.flight_status, 'Назначен на заказ')
        try:
            page.wait_for_filtered_rows("Статус в рейсе", "Назначен на заказ", "И-20250311090229")
        except TimeoutException:
            pass
        snapshot(page, 'назначен на заказ', 'И-20250311090229')
    elif role == 'lke-extra':
        page = open_page(base, sidebar, 'tractors_list_button', Filter)
        for plate in ('Е406НУ', 'ВТЯГ-20240421205938', 'ТЯГ-20250826185053'):
            search(page, page.number_of_tractor, plate)
            snapshot(page, 'тягач', plate)
    elif role == 'lke-trailer':
        page = open_page(base, sidebar, 'trailers_list_button', Filter)
        page.move_to_element(page.flight_status_trailer)
        page.click_on_the_cross(page.cross_status_in_flight_trailer)
        for plate in ('ПП20240126103514', '20240508111201', 'ПП-20250309203400', 'ВПП-20250705143630'):
            search(page, page.number_of_trailer, plate)
            snapshot(page, 'полуприцеп', plate)
    elif role == 'lkp-extra':
        page = open_page(base, sidebar, 'drivers_list_button', Manual)
        page.move_to_element(page.status_on_flight)
        page.click_on_the_cross(page.cross_three)
        for surname in ('нетзаказов', 'Ф-20240515185027', 'Ф-20241204160029', 'Ф-20240806185159'):
            search(page, page.surname_driver, surname)
            snapshot(page, 'водитель', surname)
        page = open_page(base, sidebar, 'trailers_list_button', Manual)
        page.move_to_element(page.status_on_flight_three)
        page.click_on_the_cross(page.cross_four)
        for plate in ('СЛОТОВ_ПРИЦЕП', 'НАЗАКАЗОВ_ПРИЦЕП', 'ПП20240126103514'):
            search(page, page.trailer_number, plate)
            snapshot(page, 'полуприцеп', plate)
    elif role == 'lkp-trailer':
        page = open_page(base, sidebar, 'trailers_list_button', Manual)
        page.move_to_element(page.status_on_flight_three)
        page.click_on_the_cross(page.cross_four)
        search(page, page.trailer_number, 'ПП-20250309203400')
        snapshot(page, 'кандидат из сценария ЛКЭ', 'ПП-20250309203400')
        search(page, page.trailer_number, '')
        for status in ('Назначен на заказ', 'На заказе'):
            select(page, page.status_on_flight_three, status)
            candidates = page.driver.execute_script(r'''
                const status = arguments[0];
                const headers = [...document.querySelectorAll('thead th')].map(e => e.innerText.trim());
                const statusIndex = headers.indexOf('Статус в рейсе');
                const plateIndex = headers.indexOf('Госномер');
                return [...document.querySelectorAll('tr[data-row-key]')].filter(row =>
                    row.getClientRects().length && row.cells[statusIndex]?.innerText.trim() === status
                ).map(row => row.cells[plateIndex]?.innerText.trim()).filter(value => /^(?:В?ПП-?20)[0-9]{12}$/.test(value || '')).slice(0, 3);
            ''', status)
            with (folder / f'probe-{role}.jsonl').open('a', encoding='utf-8') as log:
                log.write(json.dumps({'status':status,'candidates':candidates}, ensure_ascii=False)+'\n')
            if candidates:
                page.move_to_element(page.status_on_flight_three)
                page.click_on_the_cross(page.cross_four)
                search(page, page.trailer_number, candidates[0])
                snapshot(page, 'кандидат без фильтра статуса', candidates[0])
                search(page, page.trailer_number, '')
    elif role == 'lkp-added':
        page = open_page(base, sidebar, 'trailers_list_button', Manual)
        page.dropdown_without_input(page.status_in_system_three, 'Активный')
        for status in ('Назначен на заказ', 'На заказе'):
            select(page, page.status_on_flight_three, status)
            try:
                page.wait_for_filtered_rows('Статус в рейсе', status)
            except TimeoutException:
                pass
            data = page.driver.execute_script(r'''
                const expected = arguments[0];
                const headers = [...document.querySelectorAll('thead th')].map(e => e.innerText.trim());
                const status = headers.indexOf('Статус в рейсе');
                const number = headers.indexOf('Госномер');
                const rows = [...document.querySelectorAll('tr[data-row-key]')].filter(row => row.getClientRects().length);
                const matches = rows.filter(row => row.cells[status]?.innerText.trim() === expected);
                return {rows:rows.length, matches:matches.length, plate:matches.length === 1 ? matches[0].cells[number]?.innerText.trim() : null};
            ''', status)
            with (folder / f'probe-{role}.jsonl').open('a', encoding='utf-8') as log:
                log.write(json.dumps({'status':status,**data}, ensure_ascii=False)+'\n')
            if data['plate']:
                search(page, page.trailer_number, data['plate'])
                snapshot(page, status, data['plate'])
                search(page, page.trailer_number, '')
    elif role == 'lkz':
        page = open_page(base, sidebar, 'tariffs_list_button', Manual)
        search(page, page.tariff_name, 'ГГ-20250705130741')
        snapshot(page, 'тариф', 'ГГ-20250705130741', page.tariff_name)
        select(page, page.tariff_status, 'Не активный')
        snapshot(page, 'тариф при неактивном статусе', 'ГГ-20250705130741')
        select(page, page.tariff_status, 'Активный')
        snapshot(page, 'тариф при активном статусе', 'ГГ-20250705130741')
    else:
        page = open_page(base, sidebar, 'tariffs_list_button', Manual)
        search(page, page.tariff_name, 'ПБ-20251224202829')
        snapshot(page, 'тариф', 'ПБ-20251224202829', page.tariff_name)
        select(page, page.tariff_status, 'Активный')
        snapshot(page, 'тариф при активном статусе', 'ПБ-20251224202829')
        select(page, page.tariff_status, 'Не активный')
        snapshot(page, 'тариф при неактивном статусе', 'ПБ-20251224202829')
        select(page, page.tariff_status, 'Активный')
        search(page, page.tariff_name, 'ПЧ-20250705130434')
        snapshot(page, 'тариф контрольный при активном статусе', 'ПЧ-20250705130434')
        select(page, page.tariff_status, 'Не активный')
        snapshot(page, 'тариф контрольный при неактивном статусе', 'ПЧ-20250705130434')
        page = open_page(base, sidebar, 'drivers_list_button', Manual)
        page.move_to_element(page.status_in_system)
        page.click_on_the_cross(page.cross_two)
        page.move_to_element(page.status_on_flight)
        page.click_on_the_cross(page.cross_three)
        search(page, page.surname_driver, 'Ф-20241210204128')
        snapshot(page, 'водитель', 'Ф-20241210204128', page.surname_driver)
        page = open_page(base, sidebar, 'trailers_list_button', Manual)
        page.move_to_element(page.status_on_flight_three)
        page.click_on_the_cross(page.cross_four)
        search(page, page.trailer_number, 'ПП-20240417124736')
        snapshot(page, 'полуприцеп', 'ПП-20240417124736', page.trailer_number)
        page.click_button(page.type_road_transport)
        page.click_button(page.special_transportation)
        snapshot(page, 'выпадающий список кузова', 'ПП-20240417124736')
        page = open_page(base, sidebar, 'transports_list_button', Manual)
        search(page, page.transport_number, 'ТС20240116131611')
        snapshot(page, 'транспорт', 'ТС20240116131611', page.transport_number)
finally:
    base.driver.quit()
