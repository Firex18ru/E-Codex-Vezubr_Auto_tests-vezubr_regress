import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
import pytest
import tests.conftest as conftest
from pages.custom_field_param_page import CustomFieldParam
from selenium.webdriver.common.by import By

os.environ["HEADLESS"] = "false"
os.environ["USE_SELENOID"] = "false"
folder = Path(__file__).resolve().parent
run = sys.argv[1]
conftest.FAILURES_DIR = folder / (run + "-failures")
get_element = CustomFieldParam.get_element

def inspect_element(self, info, wait_type="clickable", timeout=10):
    result = get_element(self, info, wait_type, timeout)
    if info["name"] == "click_ok":
        elements = self.driver.find_elements(By.XPATH, info["xpath"])
        entries = [{"displayed": item.is_displayed(), "enabled": item.is_enabled()} for item in elements]
        with (folder / (run + "-locators.jsonl")).open("a", encoding="utf-8") as log:
            log.write(json.dumps({"nodeid": os.getenv("PYTEST_CURRENT_TEST"), "matches": entries}) + "\n")
    return result

CustomFieldParam.get_element = inspect_element
raise SystemExit(pytest.main([*sys.argv[2:], "--domain=com", "-q", "--tb=short", "-o", "addopts=", "--reruns", "0", "--show-capture=no", f"--junitxml={folder / (run + '.xml')}"]))
