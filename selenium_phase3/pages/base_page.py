# pages/base_page.py
# ===========================================================
# LESSON 14 – Base Page (Page Object Model Foundation)
#
# The Page Object Model (POM) is a DESIGN PATTERN.
# Instead of writing raw Selenium code in every test,
# we create a "Page" class for each web page.
# Each class has methods that represent actions on that page.
#
# BasePage = the parent class every page will inherit from.
# It holds common helper methods (find, click, type, wait…)
# ===========================================================

import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    """
    Every Page class will inherit from BasePage.
    self.driver  → the Chrome browser
    self.wait    → a WebDriverWait object (handles dynamic pages)
    """

    BASE_URL = "https://www.saucedemo.com"
    TIMEOUT = 10  # seconds to wait before giving up

    def __init__(self, driver):
        self.driver = driver
        # WebDriverWait polls the page every 500ms until TIMEOUT seconds
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    # ----------------------------------------------------------------
    # LESSON 15 – Waits & Expected Conditions
    # ----------------------------------------------------------------
    def find_element(self, locator):
        """
        Wait until the element is VISIBLE on screen, then return it.
        locator is a tuple: (By.ID, "username")
        """
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Element not found: {locator}"
        )

    def find_elements(self, locator):
        """Wait for at least one element to be present, return the list."""
        return self.wait.until(
            EC.presence_of_all_elements_located(locator),
            message=f"Elements not found: {locator}"
        )

    def click(self, locator):
        """Wait until element is CLICKABLE, then click it."""
        element = self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Element not clickable: {locator}"
        )
        element.click()

    def type_text(self, locator, text):
        """Find the element, clear it, then type text into it."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Return the visible text of an element."""
        return self.find_element(locator).text

    def is_displayed(self, locator):
        """Return True if element is visible, False otherwise."""
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False

    def navigate_to(self, path=""):
        """Open a URL in the browser."""
        self.driver.get(self.BASE_URL + path)

    # ----------------------------------------------------------------
    # LESSON 16 – Screenshots
    # ----------------------------------------------------------------
    def take_screenshot(self, name):
        """
        Manually save a screenshot.
        name      → filename (without extension)
        Saves to: screenshots/<name>.png
        """
        os.makedirs("screenshots", exist_ok=True)
        path = f"screenshots/{name}.png"
        self.driver.save_screenshot(path)
        print(f"📸 Screenshot: {path}")
        return path
