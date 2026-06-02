import pytest
import json
from playwright.sync_api import Page

@pytest.fixture(scope="session")
def config():
    """Load configuration from config.json."""
    with open("config.json", "r") as f:
        return json.load(f)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to take a screenshot on test failure."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot_path = f"screenshots/{item.nodeid.replace('::', '_')}.png"
            page.screenshot(path=screenshot_path, full_page=True)
            print(f"\nScreenshot saved to {screenshot_path}")
