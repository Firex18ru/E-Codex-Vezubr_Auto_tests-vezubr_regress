import json
import re
import runpy
import sys
from pathlib import Path
from urllib.parse import urlsplit

from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException

sys.path.insert(0, str(Path.cwd()))
from base.base_class import Base

folder = Path(__file__).resolve().parent
original_get_element = Base.get_element
original_chrome = webdriver.Chrome


def chrome(*args, **kwargs):
    kwargs["options"].set_capability("goog:loggingPrefs", {"performance": "ALL"})
    return original_chrome(*args, **kwargs)


def save_request_outcomes(driver):
    requests = {}
    for entry in driver.get_log("performance"):
        event = json.loads(entry["message"])["message"]
        params = event["params"]
        request_id = params.get("requestId")
        if event["method"] == "Network.requestWillBeSent":
            request = params["request"]
            host = urlsplit(request["url"]).hostname
            if request["method"] in {"POST", "PUT", "PATCH"} and host in {"api.vezubr.com", "producer.vezubr.com"}:
                requests[request_id] = {"host": host, "method": request["method"]}
        elif request_id in requests and event["method"] == "Network.responseReceived":
            requests[request_id]["status"] = params["response"]["status"]
        elif request_id in requests and event["method"] == "Network.loadingFailed":
            error = params["errorText"]
            if re.fullmatch(r"(?:net::)?ERR_[A-Z0-9_]+", error):
                requests[request_id]["error"] = error
    return list(requests.values())[-8:]


webdriver.Chrome = chrome


def get_element(self, info, wait_type="clickable", timeout=10):
    try:
        return original_get_element(self, info, wait_type, timeout)
    except TimeoutException:
        if info["name"] in {"user_email_input", "sidebar_button", "click_ok"}:
            entry = {"locator": info["name"]}
            try:
                url = urlsplit(self.driver.current_url)
                entry["host"] = url.hostname
                entry["route"] = url.path if url.path in {"/", "/login"} else "other"
                state = self.driver.execute_script("""
                    const nav = performance.getEntriesByType('navigation')[0];
                    return {
                        ready: document.readyState,
                        passwordInputs: document.querySelectorAll('input[type=password]').length,
                        status: nav?.responseStatus ?? null,
                        error: document.querySelector('#error-code, .error-code')?.textContent ?? ''
                    };
                """)
                error = state.pop("error").strip()
                if re.fullmatch(r"(?:net::)?ERR_[A-Z0-9_]+", error):
                    entry["chrome_error"] = error
                entry.update(state)
                if info["name"] == "click_ok":
                    entry["requests"] = save_request_outcomes(self.driver)
            except WebDriverException as error:
                entry["diagnostic_error"] = type(error).__name__
            with (folder / f"{sys.argv[1]}-setup.jsonl").open("a", encoding="utf-8") as log:
                log.write(json.dumps(entry) + "\n")
        raise


Base.get_element = get_element
runpy.run_path(str(folder / "run.py"), run_name="__main__")
