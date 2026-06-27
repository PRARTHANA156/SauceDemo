# pages/login_page.py
# ===========================================================
# LESSON 15 – Locators + Page Object
#
# Locators = how Selenium FINDS elements on the page.
# Types of locators:
#   By.ID         → most reliable, fastest
#   By.NAME       → the "name" attribute
#   By.CLASS_NAME → CSS class
#   By.XPATH      → path through the HTML tree
#   By.CSS_SELECTOR → CSS rules
#
# We store locators as CLASS-LEVEL tuples so they are
# defined ONCE and reused everywhere.
# ===========================================================

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Represents the Login page: https://www.saucedemo.com/
    """

    # ----------------------------------------------------------------
    # LOCATORS  (class-level constants – define once, use everywhere)
    # ----------------------------------------------------------------
    USERNAME_INPUT    = (By.ID, "user-name")         # <input id="user-name">
    PASSWORD_INPUT    = (By.ID, "password")           # <input id="password">
    LOGIN_BUTTON      = (By.ID, "login-button")       # <input id="login-button">
    ERROR_MESSAGE     = (By.CSS_SELECTOR, "[data-test='error']")  # error banner
    PAGE_LOGO         = (By.CLASS_NAME, "login_logo")  # "Swag Labs" logo

    # ----------------------------------------------------------------
    # ACTIONS  (methods that describe what a user can DO on this page)
    # ----------------------------------------------------------------

    def open(self):
        """Navigate to the login page."""
        self.navigate_to("/")
        return self  # allow chaining: LoginPage(driver).open().login(...)

    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    def click_login(self):
        self.click(self.LOGIN_BUTTON)
        return self

    def login(self, username, password):
        """One-step helper: fill both fields and click login."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    # ----------------------------------------------------------------
    # ASSERTIONS / GETTERS
    # ----------------------------------------------------------------

    def get_error_message(self):
        """Return the text of the red error banner."""
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self):
        """Return True if an error message is visible."""
        return self.is_displayed(self.ERROR_MESSAGE)

    def is_logo_visible(self):
        """Return True if the Swag Labs logo is on screen."""
        return self.is_displayed(self.PAGE_LOGO)
