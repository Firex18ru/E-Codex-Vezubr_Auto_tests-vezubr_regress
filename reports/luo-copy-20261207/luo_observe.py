import json
import re
import subprocess
from urllib.parse import urlsplit
from selenium import webdriver
from pages.tariff_luo_add_page import LUOTariffAdd

chrome_init = webdriver.Chrome.__init__
click = LUOTariffAdd.click_button
drivers = []


def init(self, *args, **kwargs):
    kwargs["options"].set_capability("goog:loggingPrefs", {"performance": "ALL"})
    chrome_init(self, *args, **kwargs)
    proc = self.service.process
    child = subprocess.run(
        ["powershell", "-NoProfile", "-Command",
         f"(Get-CimInstance Win32_Process -Filter 'ParentProcessId={proc.pid} AND Name=''chrome.exe''').ProcessId"],
        capture_output=True, text=True)
    drivers.append((proc, [int(pid) for pid in child.stdout.split() if pid.isdigit()]))


def numeric(value, path=""):
    if isinstance(value, dict):
        return {k: v for key, item in value.items() for k, v in numeric(item, f"{path}.{key}").items()}
    if isinstance(value, list):
        return {k: v for i, item in enumerate(value) for k, v in numeric(item, f"{path}[{i}]").items()}
    if type(value) in (int, float) or (isinstance(value, str) and re.fullmatch(r"-?\d+(?:[.,]\d+)?", value)):
        return {path: [type(value).__name__, value]}
    if isinstance(value, str) and "целым числом" in value:
        return {path: "целочисленная валидация"}
    return {}


def trace(driver):
    events = [json.loads(e["message"])["message"] for e in driver.get_log("performance")]
    requests = {}
    for entry in events:
        params = entry["params"]
        if entry["method"] == "Network.requestWillBeSent":
            req = params["request"]
            path = urlsplit(req["url"]).path
            if "/tariff" in path.lower() and not path.endswith("/list") and req["method"] in ("POST", "PUT", "PATCH", "DELETE"):
                requests[params["requestId"]] = path
                try:
                    body = numeric(json.loads(req.get("postData", "{}")))
                except ValueError:
                    body = {}
                print("TARIFF_HTTP", req["method"], path, json.dumps(body, ensure_ascii=False))
        if entry["method"] == "Network.responseReceived" and params["requestId"] in requests:
            body = {}
            try:
                raw = driver.execute_cdp_cmd("Network.getResponseBody", {"requestId": params["requestId"]})
                body = numeric(json.loads(raw["body"]))
            except Exception:
                pass
            print("TARIFF_RESPONSE", requests[params["requestId"]], params["response"]["status"],
                  json.dumps(body, ensure_ascii=False))


def state(driver):
    return driver.execute_script("""
        return {
            path: location.pathname,
            cells: [...document.querySelectorAll('.tariff-cost-wrap')].slice(0, 9)
                .map(e => [e.className, e.innerText.trim(), e.querySelector('input')?.value, e.closest('td')?.cellIndex]),
            costRow: [...document.querySelectorAll("tr")].find(r => r.cells[0]?.innerText.trim() === "Грузчик")?.innerText.trim(),
            modals: [...document.querySelectorAll('.ant-modal-content')]
                .filter(e => e.getBoundingClientRect().width && e.closest('.ant-modal-wrap')?.getClientRects().length)
                .map(e => e.innerText.trim())
                .filter(s => /тариф|целым числом/i.test(s))
        };
    """)


def observed_click(self, target, *args, **kwargs):
    if target in (self.price_input, self.price_hour_input, self.price_mrr_input):
        result = click(self, target, *args, **kwargs)
        print("TARIFF_EDITOR", target["name"], json.dumps(state(self.driver), ensure_ascii=False))
        return result
    if target is self.copy_tariff_button:
        result = click(self, target, *args, **kwargs)
        print("TARIFF_COPY_FORM", json.dumps(state(self.driver), ensure_ascii=False))
        return result
    if target is self.add_tariff_button or target is self.keep_source_button:
        print("TARIFF_BEFORE", target["name"], json.dumps(state(self.driver), ensure_ascii=False))
        if target is self.keep_source_button:
            trace(self.driver)
    return click(self, target, *args, **kwargs)


def pytest_configure():
    webdriver.Chrome.__init__ = init
    LUOTariffAdd.click_button = observed_click


def pytest_runtest_logreport(report):
    if report.when == "teardown":
        for proc, chrome_pids in drivers:
            print("CHROMEDRIVER", proc.pid, "exit", proc.poll())
            for chrome_pid in chrome_pids:
                result = subprocess.run(["powershell", "-NoProfile", "-Command",
                                         f"if (Get-Process -Id {int(chrome_pid)} -ErrorAction SilentlyContinue) {{ exit 1 }}"],
                                        capture_output=True)
                print("CHROME", chrome_pid, "alive", result.returncode == 1)


def pytest_runtest_teardown(item):
    fixture = item.funcargs.get("base_fixture")
    if fixture and fixture[0].driver:
        driver = fixture[0].driver
        print("TARIFF_END", json.dumps(state(driver), ensure_ascii=False))
        trace(driver)




