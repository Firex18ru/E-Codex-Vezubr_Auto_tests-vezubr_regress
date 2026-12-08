import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
import pytest
import tests.conftest as conftest
from pages.filter_directory_page import Filter, Manual

os.environ.update(HEADLESS="false", USE_SELENOID="false")
folder = Path(__file__).resolve().parent
run = sys.argv[1]
conftest.FAILURES_DIR = folder / f"{run}-failures"
conftest.FAILURES_DIR.mkdir(exist_ok=True)
original = Filter.verify_text_on_page

def inspect(self, text, should_exist=True):
    try:
        original(self, text, should_exist)
    except AssertionError:
        data = self.driver.execute_script("""
            const expected = arguments[0];
            const rows = [...document.querySelectorAll('tr[data-row-key]')].filter(row => row.getClientRects().length);
            const states = {};
            const known = /^(Активный|Неактивный|Не активный|Нет заказов|На заказе|Назначен на заказ|Эксплуатация приостановлена|Работа приостановлена|Грузовая)$/;
            for (const row of rows) {
                for (const cell of row.cells) {
                    const value = cell.innerText.trim();
                    if (known.test(value)) states[value] = (states[value] || 0) + 1;
                }
            }
            return {
                rows: rows.length, states,
                selections: [...document.querySelectorAll('.ant-select-selection-selected-value,.ant-select-selection__choice__content')].map(e => e.textContent.trim()).filter(value => known.test(value)),
                expectedInRows: rows.filter(row => row.innerText.includes(expected)).length,
                requests: performance.getEntriesByType('resource').filter(e => ['fetch','xmlhttprequest'].includes(e.initiatorType)).slice(-8).map(e => ({path: new URL(e.name).pathname.replace(/\\d+/g, '#'), status: e.responseStatus})),
                headers: [...document.querySelectorAll('thead th')].slice(0, 25).map(cell => cell.innerText.trim())
            }
        """, text)
        with (folder / f"{run}-diagnostics.jsonl").open("a", encoding="utf-8") as log:
            log.write(json.dumps({"nodeid": os.getenv("PYTEST_CURRENT_TEST"), "expected": text, "should_exist": should_exist, **data}, ensure_ascii=False) + "\n")
        raise

Filter.verify_text_on_page = inspect
Manual.verify_text_on_page = inspect
raise SystemExit(pytest.main([
    *sys.argv[2:], "--domain=com", "-q", "--tb=short", "-o", "addopts=", "--reruns", "0",
    "--show-capture=no", f"--junitxml={folder / (run + '.xml')}"
]))
