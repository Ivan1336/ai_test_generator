import pytest
import json
from pathlib import Path
from playwright.sync_api import Page

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to take a screenshot on test failure."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            screenshot_path = screenshot_dir / f"{item.nodeid.replace('::', '_').replace('/', '_').replace(':', '')}.png"
            try:
                page.screenshot(path=screenshot_path, full_page=True)
                print(f"\nScreenshot saved to: {screenshot_path}")
            except Exception as e:
                print(f"\nFailed to take screenshot: {e}")

@pytest.fixture(scope="session")
def config():
    """Loads configuration from config.json."""
    config_path = Path(__file__).parent / "config.json"
    with open(config_path, "r") as f:
        return json.load(f)
