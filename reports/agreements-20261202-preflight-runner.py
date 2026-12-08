import ctypes
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))

import pytest
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from base.base_class import Base

output = os.fdopen(os.dup(sys.stdout.fileno()), 'w', encoding='utf-8', buffering=1)

def log(message):
    print(message, file=output, flush=True)

class SafetyStop(Exception):
    pass

class AgreementChecks:
    def __init__(self):
        self.drivers = []
        self.nodeid = ''
        self.make_driver = Base.get_driver
        self.click = Base.click_button

    def pytest_configure(self, config):
        out = Path(config.option.xmlpath).with_suffix('')
        for plugin in config.pluginmanager.get_plugins():
            if hasattr(plugin, 'FAILURES_DIR'):
                plugin.FAILURES_DIR = out.with_name(out.name + '-failures')

        def make_driver(cls):
            base = self.make_driver()
            driver = base.driver
            pids = {'chromedriver': driver.service.process.pid,
                    'chrome': driver.capabilities.get('goog:processID')}
            self.drivers.append((driver, pids))
            log(f'START {self.nodeid} {pids}')
            return base

        def click(page, element, *args, **kwargs):
            name = element['name']
            save = (type(page).__name__, name) in {
                ('AgreementAdd', 'add_agr_button'),
                ('ExtraAgreementAdd', 'add_extra_agr_button'),
                ('ExtraAgreementAdd', 'appoint_later_button'),
                ('ExtraAgreementAdd', 'confirm_tariff_button'),
            }
            if save or name in {'delete_extra_agr_button', 'termination_contract_button', 'yes_button'}:
                log(f'SAFETY_STOP {self.nodeid} {name}')
                raise SafetyStop(name)
            watched = type(page).__name__ in {'AgreementAdd', 'ExtraAgreementAdd'} and name in {
                'confirm_add_button', 'confirm_tariff_button'}
            if watched:
                from selenium.webdriver.support.ui import WebDriverWait
                def unique_clickable(driver):
                    matches = driver.find_elements(By.XPATH, element['xpath'])
                    return len(matches) == 1 and matches[0].is_displayed() and matches[0].is_enabled()
                WebDriverWait(page.driver, 10).until(unique_clickable, f'Expected one clickable {name}')
                log(f'LOCATOR {self.nodeid} {name} matches=1 visible_enabled=1')
            result = self.click(page, element, *args, **kwargs)
            if watched:
                log(f'CLICK_OK {self.nodeid} {name}')
            return result

        Base.get_driver = classmethod(make_driver)
        Base.click_button = click

    def pytest_runtest_logstart(self, nodeid, location):
        self.nodeid = nodeid

    @pytest.hookimpl(hookwrapper=True, tryfirst=True)
    def pytest_runtest_makereport(self, item, call):
        outcome = yield
        report = outcome.get_result()
        if not report.failed:
            return
        exc = call.excinfo.value
        edo = False
        if self.drivers:
            try:
                titles = self.drivers[-1][0].find_elements(By.CSS_SELECTOR, '.ant-modal-title')
                edo = any(t.is_displayed() and 'Регистрация в ЭПД' in t.text for t in titles)
            except Exception:
                pass
        overlay = isinstance(exc, ElementClickInterceptedException) and 'ant-modal' in str(exc)
        log(f'FAIL_INFO {item.nodeid} phase={report.when} type={type(exc).__name__} '
            f'edo_visible={edo} edo_intercept={edo and overlay}')

    def cleanup(self):
        while self.drivers:
            driver, pids = self.drivers.pop()
            if driver.service.process is not None and driver.service.process.poll() is None:
                driver.quit()
            for name, pid in pids.items():
                if not pid:
                    raise RuntimeError(f'Missing PID for {name}')
                handle = ctypes.windll.kernel32.OpenProcess(0x00100000, False, pid)
                exited = not handle
                if handle:
                    exited = ctypes.windll.kernel32.WaitForSingleObject(handle, 7000) == 0
                    ctypes.windll.kernel32.CloseHandle(handle)
                log(f'BROWSER {self.nodeid} {name}={pid} exited={exited}')
                if not exited:
                    raise RuntimeError(f'Browser process still running: {name} {pid}')

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_protocol(self, item, nextitem):
        try:
            yield
        finally:
            self.cleanup()

    def pytest_sessionfinish(self, session, exitstatus):
        self.cleanup()

raise SystemExit(pytest.main(sys.argv[1:], plugins=[AgreementChecks()]))

