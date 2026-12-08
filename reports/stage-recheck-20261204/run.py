import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

folder = Path(__file__).resolve().parent
repo = folder.parent.parent
sys.path.insert(0, str(repo))
os.chdir(repo)

import pytest

os.environ.update(HEADLESS="false", USE_SELENOID="false", PYTEST_ADDOPTS="")
import tests.conftest as conftest

def nodes(text):
    return re.findall(r"`(tests/[^ `]+::[^ `]+)`", text)

def scope():
    base = {
        json.loads(path.read_text(encoding="utf-8-sig"))["nodeid"]
        for path in Path("repair/baseline/20261201-131550/failures").glob("*.json")
    }
    plan = Path("repair/PLAN.md").read_text(encoding="utf-8")
    progress = Path("repair/PROGRESS.md").read_text(encoding="utf-8")
    pending = set(nodes(plan.split("### FIXED_PENDING_BACKEND")[1].split("## Закрыто")[0]))
    queue, final = plan.split("## Очередь ремонта")[1].split("### Заключительный этап")
    deferred = set(nodes(final))
    planned = nodes(queue)
    report = Path("reports/custom-field-20261203/lkp-postfix-20261204.xml")
    confirmed = {
        f"{case.attrib['classname'].replace('.', '/')}.py::{case.attrib['name']}"
        for case in ET.parse(report).iter("testcase") if not list(case)
    } & set(planned)
    for node in confirmed:
        assert node in progress
    selected = [node for node in planned if node not in confirmed]
    former_pass = base - set(planned) - pending - deferred
    partitions = [set(selected), former_pass | confirmed, pending, deferred]
    assert set.union(*partitions) == base
    assert [len(group) for group in partitions] == [43, 109, 9, 17]
    assert len(selected) == 43 and sum(map(len, partitions)) == len(base) == 178
    for name, group in zip(
        ["nodeids", "prior-pass", "pending-backend", "deferred"], partitions
    ):
        (folder / f"{name}.txt").write_text(
            "\n".join(selected if name == "nodeids" else sorted(group)) + "\n",
            encoding="utf-8",
        )
    return selected

class RecordPhases:
    def pytest_collection_finish(self, session):
        collected = [item.nodeid for item in session.items]
        (folder / "collected.txt").write_text("\n".join(collected) + "\n", encoding="utf-8")
        if collected != selected or session.testsfailed:
            pytest.exit("Collected queue does not match the reconciled scope.", returncode=4)

    def pytest_runtest_logreport(self, report):
        record = {
            "nodeid": report.nodeid,
            "phase": report.when,
            "outcome": report.outcome,
            "duration": round(report.duration, 3),
            "xfail": hasattr(report, "wasxfail"),
        }
        with (folder / "phases.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record) + "\n")

selected = scope()
conftest.FAILURES_DIR = folder / "failures"
raise SystemExit(pytest.main([
    *selected, "--domain=com", "-q", "--tb=short", "-o", "addopts=",
    "-o", "maxfail=0", "-p", "no:rerunfailures",
    "--show-capture=no", f"--junitxml={folder / 'run.xml'}",
], plugins=[RecordPhases()]))

