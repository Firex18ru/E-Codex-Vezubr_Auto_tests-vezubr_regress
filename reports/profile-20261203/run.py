import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
import tests.conftest as conftest
from pages.profile_page import Profile

os.environ.update(HEADLESS="false", USE_SELENOID="false")
folder = Path(__file__).resolve().parent
run = sys.argv[1]
conftest.FAILURES_DIR = folder / f"{run}-failures"
get_element = Profile.get_element


def record(self, name, data):
    with (folder / f"{run}-diagnostics.jsonl").open("a", encoding="utf-8") as log:
        log.write(json.dumps({"nodeid": os.getenv("PYTEST_CURRENT_TEST"), "step": name, "data": data},
                             ensure_ascii=False) + "\n")


def inspect_element(self, info, wait_type="clickable", timeout=10):
    name = info["name"]
    try:
        result = get_element(self, info, wait_type, timeout)
    except TimeoutException:
        if name == "Reference element" and "Профиль успешно обновлен" in info.get("xpath", ""):
            data = self.driver.execute_script("""
                return {
                    notices: [...(window.profileSaveNotices || [])],
                    requests: performance.getEntriesByType('resource').filter(entry =>
                        entry.startTime >= window.profileSaveStarted &&
                        ['fetch', 'xmlhttprequest'].includes(entry.initiatorType)
                    ).slice(-12).map(entry => ({
                        resource: new URL(entry.name).pathname.replace(/\\d+/g, '#'),
                        status: entry.responseStatus
                    }))
                };
            """)
            record(self, name, data)
        raise
    if name in {"confirm_button", "groups_delete_button", "confirm_group_delete_button"}:
        record(self, name, [{"visible": element.is_displayed(), "enabled": element.is_enabled()}
                            for element in self.driver.find_elements(By.XPATH, info["xpath"])])
    return result


delete_group = Profile.delete_group


def inspect_delete_group(self, group_name):
    try:
        return delete_group(self, group_name)
    except TimeoutException:
        record(self, "group_table", self.driver.execute_script("""
            const name = arguments[0];
            return [...document.querySelectorAll('table')].map(table => ({
                region: table.parentElement.className,
                rows: [...table.querySelectorAll('tbody tr')].filter(row =>
                    [...row.cells].some(cell => cell.textContent.trim() === name)
                ).map(row => ({
                    key: row.getAttribute('data-row-key') !== null,
                    visible: !!row.getClientRects().length,
                    icons: [...row.querySelectorAll('img[alt=trashBinBlack]')].map(icon => ({
                        visible: !!icon.getClientRects().length && getComputedStyle(icon).visibility === 'visible'
                    }))
                }))
            })).filter(t => t.rows.length);
        """, group_name))
        raise


Profile.get_element = inspect_element
Profile.delete_group = inspect_delete_group
click_button = Profile.click_button


def inspect_save(self, info, *args, **kwargs):
    if info["name"] == "save_button":
        self.driver.execute_script("""
            window.profileSaveObserver?.disconnect();
            window.profileSaveStarted = performance.now();
            window.profileSaveNotices = new Set();
            window.profileSaveObserver = new MutationObserver(() => {
                for (const e of document.querySelectorAll(
                    '.ant-modal-confirm-content,.ant-message-notice-content,.ant-notification-notice-description,' +
                    '.ant-form-explain,.vz-form-item__error,[role=alert]'
                )) {
                    const text = e.innerText.trim();
                    if (text && e.getClientRects().length && window.profileSaveNotices.size < 12) {
                        window.profileSaveNotices.add(
                            text.replace(/[\\w.+-]+@[\\w.-]+/g, '[email]').replace(/\\d{4,}/g, '[number]').slice(0, 160)
                        );
                    }
                }
            });
            window.profileSaveObserver.observe(document.body, {
                subtree: true, childList: true, characterData: true, attributes: true
            });
        """)
    return click_button(self, info, *args, **kwargs)


Profile.click_button = inspect_save
raise SystemExit(pytest.main([
    *sys.argv[2:], "--domain=com", "-q", "--tb=short", "-o", "addopts=", "--reruns", "0",
    "--show-capture=no", f"--junitxml={folder / (run + '.xml')}"
]))
