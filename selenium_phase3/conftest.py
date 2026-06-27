# conftest.py
# ===========================================================
# LESSON 11 – What is conftest.py?
# This file is automatically loaded by pytest BEFORE any test.
# We put "fixtures" here – reusable setup / teardown helpers.
# ===========================================================

import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


# ----------------------------------------------------------------
# LESSON 12 – Browser Fixture (Setup & Teardown)
# ----------------------------------------------------------------
@pytest.fixture(scope="function")
def driver():
    """
    'scope=function' means: spin up a NEW browser for EVERY test.
    Steps:
      1. Configure Chrome options (headless = no visible window)
      2. Launch Chrome using webdriver-manager (auto-downloads driver)
      3. Maximise the window
      4. Yield the driver to the test (test runs here)
      5. After the test, quit the browser (teardown)
    """

    # --- Chrome Options ---
    options = Options()
    options.add_argument("--headless")           # Run without opening a visible window
    options.add_argument("--no-sandbox")         # Required in many CI environments
    options.add_argument("--disable-dev-shm-usage")  # Prevents crashes on low memory
    options.add_argument("--window-size=1920,1080")  # Set a fixed window size

    # --- Launch Chrome ---
    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.maximize_window()

    # --- Give the driver to the test ---
    yield browser

    # --- Teardown: runs after the test, pass or fail ---
    browser.quit()


# ----------------------------------------------------------------
# LESSON 13 – Screenshot on Failure Fixture
# ----------------------------------------------------------------
@pytest.fixture(autouse=True)
def screenshot_on_failure(request, driver):
    """
    'autouse=True' means this fixture runs for EVERY test automatically.
    If a test FAILS, we capture a screenshot and save it in /screenshots/.
    """
    yield  # test runs here

    if request.node.rep_call.failed:
        # Create folder if it doesn't exist
        os.makedirs("screenshots", exist_ok=True)

        # Build a filename from the test name
        test_name = request.node.name.replace(" ", "_")
        screenshot_path = f"screenshots/FAIL_{test_name}.png"

        driver.save_screenshot(screenshot_path)
        print(f"\n📸 Screenshot saved: {screenshot_path}")


# This hook lets pytest know if a test passed or failed
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
