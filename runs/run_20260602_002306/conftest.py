import pytest
import json
from pathlib import Path
from playwright.sync_api import Page

@pytest.fixture(scope="session")
def config():
    """Load configuration from config.json."""
    config_path = Path(__file__).parent / "config.json"
    with open(config_path, "r") as f:
        return json.load(f)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to take a screenshot on test failure.
    CRITICAL INTERNALERROR FIX: This uses the correct hook and logic.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # Check if the 'page' fixture is available in the test's function arguments
        page = item.funcargs.get("page")
        if page:
            # Ensure the screenshots directory exists
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)
            
            test_name = item.nodeid.replace("::", "_").replace("/", "_").replace(".py", "")
            screenshot_path = screenshots_dir / f"{test_name}_failure.png"
            try:
                page.screenshot(path=str(screenshot_path), full_page=True)
                print(f"Screenshot saved to {screenshot_path}")
            except Exception as e:
                print(f"Failed to take screenshot: {e}")
