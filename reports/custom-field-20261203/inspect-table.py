import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
from tests.base_test import base_test_with_login
from pages.setting_page import Settings
from selenium.webdriver.common.by import By

base, sidebar = base_test_with_login("com", "lke")
try:
    sidebar.click_button(sidebar.settings_button, do_assert=True)
    settings = Settings(base.driver)
    settings.click_button(settings.custom_field)
    settings.get_element(settings.add_field)
    data = base.driver.execute_script("""
    const report = [];
    for (const row of document.querySelectorAll('tr')) {
        const name = [...row.cells].find(cell => cell.textContent.trim().startsWith('Автотест '));
        const icon = row.querySelector('img[alt="editBlack"]');
        if (name || icon) {
            report.push({
                testNamedRow: !!name, rowKey: row.getAttribute('data-row-key'),
                container: row.closest('.ant-table-fixed-right') ? 'fixed-right' : 'main',
                icon: !!icon, iconVisible: !!icon && !!icon.getClientRects().length && getComputedStyle(icon).visibility === 'visible'
            });
        }
    }
    const ids = new Map();
    for (const row of report) {
        if (row.rowKey !== null && !ids.has(row.rowKey)) ids.set(row.rowKey, ids.size + 1);
        row.rowKey = ids.get(row.rowKey) ?? null;
    }
    return report;
    """)
    print(json.dumps(data))
finally:
    base.driver.quit()
