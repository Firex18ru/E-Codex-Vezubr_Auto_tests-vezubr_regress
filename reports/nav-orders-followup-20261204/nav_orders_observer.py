import ctypes
import json
import os
import sys
from pathlib import Path

import pytest

folder = Path(os.environ["NAV_ORDERS_REPORT_DIR"])
processes = {}


def write_phase(record):
    with (folder / "phases.jsonl").open("a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")


def pytest_collection_finish(session):
    sys.modules["tests.conftest"].FAILURES_DIR = folder / "failures"


def chrome_still_running(pid):
    kernel = ctypes.windll.kernel32
    handle = kernel.OpenProcess(0x1000, False, pid)
    if not handle:
        return None if kernel.GetLastError() != 87 else False
    try:
        code = ctypes.c_ulong()
        return code.value == 259 if kernel.GetExitCodeProcess(handle, ctypes.byref(code)) else None
    finally:
        kernel.CloseHandle(handle)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    result = yield
    report = result.get_result()
    record = {
        "nodeid": item.nodeid,
        "phase": report.when,
        "outcome": report.outcome,
        "xfail": hasattr(report, "wasxfail"),
    }
    if report.when == "setup" and report.passed and "base_fixture" in item.funcargs:
        base, _ = item.funcargs["base_fixture"]
        driver = base.driver
        processes[item.nodeid] = (driver.service.process, driver.capabilities.get("goog:processID"))
    if report.when == "teardown" and item.nodeid in processes:
        service, chrome_pid = processes.pop(item.nodeid)
        record["chromedriver_exited"] = service.poll() is not None
        record["chrome_running"] = chrome_still_running(chrome_pid) if chrome_pid else None
    write_phase(record)
