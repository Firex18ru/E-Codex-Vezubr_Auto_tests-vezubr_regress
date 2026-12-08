import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))

import pytest
import tests.conftest as conftest

os.environ.update(HEADLESS="false", USE_SELENOID="false")
folder = Path(__file__).resolve().parent
run = sys.argv[1]
conftest.FAILURES_DIR = folder / f"{run}-failures"
raise SystemExit(pytest.main([
    *sys.argv[2:], "--domain=com", "-q", "--tb=short", "-o", "addopts=",
    "--reruns", "0", "--show-capture=no", f"--junitxml={folder / (run + '.xml')}",
]))
