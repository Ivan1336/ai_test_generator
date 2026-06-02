import pytest
import json
from pathlib import Path
from playwright.sync_api import Page

@pytest.fixture(scope="session")
def config():
    """Loads configuration from config.json."""
    config_path = Path(__file__).parent / "config.json"
    with open(config_path, "r") as f:
        return json.load(f)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to take a screenshot on test failure."""
    # Execute all other hooks to obtain the report object
    outcome = yield
    report = outcome.get_result()

    # Check if a test has failed and if a Playwright page object is available
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)
            screenshot_path = screenshot_dir / f"{item.name}.png"
            page.screenshot(path=str(screenshot_path))
            print(f"\nScreenshot saved to {screenshot_path}")