import json
import re
import subprocess
from urllib.parse import urlsplit
from selenium import webdriver

chrome_init = webdriver.Chrome.__init__
drivers = []
live_drivers = []


def init(self, *args, **kwargs):
    kwargs["options"].set_capability("goog:loggingPrefs", {"performance": "ALL"})
    chrome_init(self, *args, **kwargs)
    live_drivers.append(self)
    proc = self.service.process
    child = subprocess.run(
        ["powershell", "-NoProfile", "-Command",
         f"(Get-CimInstance Win32_Process -Filter 'ParentProcessId={proc.pid} AND Name=''chrome.exe''').ProcessId"],
        capture_output=True, text=True)
    drivers.append((proc, [int(pid) for pid in child.stdout.split() if pid.isdigit()]))



from pages.tariff_ftl_add_page import FTLTariffAdd
import pytest

ftl_click = FTLTariffAdd.click_button


def diagnostic_values(value, pattern, path=""):
    if isinstance(value, dict):
        return {key: v for k, item in value.items()
                for key, v in diagnostic_values(item, pattern, f"{path}.{k}").items()}
    if isinstance(value, list):
        return {key: v for index, item in enumerate(value)
                for key, v in diagnostic_values(item, pattern, f"{path}[{index}]").items()}
    if re.search(pattern, path, re.I) and (
            value is None or isinstance(value, (int, float))
            or value in {"Воронеж", "Мурманск", "Санкт-Петербург", "Уфа"}):
        return {path: value}
    return {}


def evidence(driver):
    print("FTL_UI", json.dumps(driver.execute_script("""
        return {
            path: location.pathname,
            tables: [...document.querySelectorAll('table')].filter(t => t.querySelector('.tariff-cost-wrap'))
              .map(t => [...t.rows].slice(0,4).map(r => [...r.cells].map(c => [c.innerText.trim(),
                [...c.querySelectorAll('.tariff-cost-wrap')].map(e => [e.className, e.innerText.trim(), e.querySelector('input')?.value])]))),
            modals: [...document.querySelectorAll('.ant-modal-content')]
              .filter(e => e.getBoundingClientRect().width && e.innerText.trim())
              .map(e => e.innerText.trim()).filter(s => /тариф|населен|целым числом/i.test(s)),
            notices: [...document.querySelectorAll('.ant-message, .ant-notification')]
              .map(e => e.innerText.trim()).filter(s => /тариф|населен|целым числом/i.test(s))
        };
    """), ensure_ascii=False))
    requests = {}
    events = [json.loads(e["message"])["message"] for e in driver.get_log("performance")]
    for event in events:
        p = event["params"]
        if event["method"] == "Network.requestWillBeSent":
            request = p["request"]
            path = urlsplit(request["url"]).path
            if "/tariff" in path.lower() and request["method"] in {"POST", "PUT", "DELETE"} and not path.endswith("/list"):
                requests[p["requestId"]] = path
                body = json.loads(request.get("postData", "{}"))
                costs = {key: value for key, value in body.items() if isinstance(value, (int, float))}
                costs.update({key: value for key, value in body.items() if key == "serviceCosts"})
                costs["parameters"] = diagnostic_values(body, r"mileage|point|price|cost|minute|downtime")
                costs["downtime"] = diagnostic_values(body, r"minute|downtime|duration")
                costs["route"] = diagnostic_values(body, r"city|settlement|locality|kladr|fias")
                costs["keys"] = list(body)
                print("FTL_REQUEST", request["method"], path, json.dumps(costs, ensure_ascii=False))
        elif event["method"] == "Network.responseReceived" and p["requestId"] in requests:
            path = requests[p["requestId"]]
            summary = {}
            try:
                raw = driver.execute_cdp_cmd("Network.getResponseBody", {"requestId": p["requestId"]})["body"]
                body = json.loads(raw)
                if "/tariff" in path:
                    matches = re.findall(r"Не удалось определить населенный пункт (?:Воронеж|Мурманск|Санкт-Петербург|Уфа)", json.dumps(body, ensure_ascii=False))
                    summary["city_resolution_errors"] = matches
                    if isinstance(body, dict):
                        summary.update({k: v for k, v in body.items() if k in {"id", "status", "code"} and isinstance(v, (int, str))})
                        errors = body.get("errors", {})
                        if isinstance(errors, dict):
                            summary["validation_fields"] = list(errors)
                        elif isinstance(errors, list):
                            summary["validation_fields"] = [
                                error.get("propertyName") for error in errors if isinstance(error, dict)
                            ]
                        summary["integer_validation"] = "целым числом" in json.dumps(body, ensure_ascii=False)
                    elif isinstance(body, int):
                        summary = {"id": body}
                elif isinstance(body, list):
                    summary = {"count": len(body)}
                elif isinstance(body, dict):
                    summary = {k: len(v) for k, v in body.items() if isinstance(v, list)}
            except Exception:
                pass
            print("FTL_RESPONSE", path, p["response"]["status"], json.dumps(summary, ensure_ascii=False))


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_teardown(item):
    fixture = item.funcargs.get("base_fixture")
    if fixture and fixture[0].driver:
        evidence(fixture[0].driver)


def pytest_runtest_logreport(report):
    if report.when == "teardown":
        for proc, chrome_pids in drivers:
            print("CHROMEDRIVER", proc.pid, "exit", proc.poll())
            for chrome_pid in chrome_pids:
                result = subprocess.run(["powershell", "-NoProfile", "-Command",
                                         f"if (Get-Process -Id {int(chrome_pid)} -ErrorAction SilentlyContinue) {{ exit 1 }}"],
                                        capture_output=True)
                print("CHROME", chrome_pid, "alive", result.returncode == 1)


def pytest_sessionfinish():
    for driver in live_drivers:
        if driver.service.process.poll() is None:
            driver.quit()

def observe_save(self, target, *args, **kwargs):
    if target is self.add_fm_tariff_button and "/tariffs/copy/" in self.driver.current_url:
        evidence(self.driver)
        result = ftl_click(self, target, *args, **kwargs)
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.common.exceptions import TimeoutException
        try:
            WebDriverWait(self.driver, 8).until(lambda driver: driver.execute_script("""
                return [...document.querySelectorAll('.ant-modal-content, .ant-message, .ant-notification')]
                    .some(e => /тариф|населен|целым числом/i.test(e.innerText) && e.getClientRects().length);
            """))
        except TimeoutException:
            pass
        evidence(self.driver)
        return result
    result = ftl_click(self, target, *args, **kwargs)
    if target is self.copy_tariff_button:
        evidence(self.driver)
    return result


def pytest_configure():
    webdriver.Chrome.__init__ = init
    FTLTariffAdd.click_button = observe_save
