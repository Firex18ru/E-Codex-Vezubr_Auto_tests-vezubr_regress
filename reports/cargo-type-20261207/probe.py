import json
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from selenium.webdriver.support.ui import WebDriverWait

from pages.filters_gm_lkz_lke_page import GmFilters
from tests.base_test import base_test_with_login


BARCODE = "2448445440000"


def query_type(driver):
    return parse_qs(urlsplit(driver.current_url).query).get("type")


def check_row(driver):
    return driver.execute_script("""
        const row = Array.from(document.querySelectorAll('tr')).find(
            row => Array.from(row.cells).some(cell => cell.innerText.trim() === arguments[0]));
        if (!row) return null;
        const headers = Array.from(row.closest('table').querySelectorAll('thead th'));
        const approved = /тип|bar code|адрес отправления/i;
        return {
            matchingCells: Array.from(row.cells).map((cell, index) => {
                const heading = headers[index]?.innerText.trim();
                return heading && approved.test(heading) ? [heading, cell.innerText.trim()] : null;
            }).filter(Boolean).map(([heading, value]) => [
                heading, /адрес/i.test(heading) ? /Ижевск/i.test(value) : value
            ]),
            exactBarcode: true
        };
    """, BARCODE)


for role in ("lke", "lkz"):
    base, _ = base_test_with_login("com", role)
    try:
        driver = base.driver
        wait = WebDriverWait(driver, 10)
        cabinet = {"lke": "expeditor", "lkz": "client"}[role]
        driver.get(f"https://{cabinet}.vezubr.com/assignments/list")
        page = GmFilters(driver)
        page.click_button_option(page.reset_filters, skip_if_not_clickable=True)
        page.dropdown_without_input(page.creation_date, "За все время")
        page.input_in_field(page.bar_code, BARCODE, wait="lst")
        wait.until(lambda d: BARCODE in urlsplit(d.current_url).query)
        barcode_row = wait.until(check_row)
        page.backspace_and_input(page.bar_code, "")
        wait.until(lambda d: BARCODE not in urlsplit(d.current_url).query)
        page.input_in_field(page.departure_address_gm, "Ижевск", wait="lst")
        page.dropdown_without_input(page.type_gm, "Короб")
        wait.until(query_type)
        box = query_type(driver)
        page.dropdown_without_input(page.type_gmv2, "Палета")
        wait.until(lambda d: query_type(d) == ["pallet"])
        page.dropdown_without_input(page.type_gmv2, "Мешок")
        immediate = query_type(driver)
        wait.until(lambda d: query_type(d) and query_type(d) != ["pallet"])
        bag_row = wait.until(check_row)
        print(json.dumps({"role": role, "barcode_row": barcode_row, "box_type": box,
                          "immediately_after_click": immediate, "bag_type": query_type(driver),
                          "filtered_row": bag_row}), flush=True)
    finally:
        base.driver.quit()
