# tests/test_login.py
# ===========================================================
# LESSON 11 & 12 – Writing Your First Selenium Tests
#
# pytest conventions:
#   • Test FILE names start with  test_
#   • Test CLASS names start with Test
#   • Test METHOD names start with test_
#
# Each test method:
#   1. ARRANGE – set up the page / data
#   2. ACT     – do the thing
#   3. ASSERT  – check the result
# ===========================================================

import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.test_data import Users, Messages


class TestLogin:
    """
    Lesson 11 – Test Suite: Login functionality
    Tests covered:
      ✅ Successful login with valid credentials
      ✅ Login with locked-out user
      ✅ Login with wrong credentials
      ✅ Login with empty fields
      ✅ Screenshot capture on success
    """

    # ----------------------------------------------------------------
    # TEST 1 – Happy Path: Valid login
    # ----------------------------------------------------------------
    def test_valid_login_redirects_to_inventory(self, driver):
        """
        GIVEN I open the login page
        WHEN  I enter valid credentials and click Login
        THEN  I should see the Products page
        """
        # ARRANGE
        login_page = LoginPage(driver)
        login_page.open()

        # ACT
        login_page.login(
            Users.STANDARD["username"],
            Users.STANDARD["password"]
        )

        # ASSERT – are we on the inventory page?
        inventory = InventoryPage(driver)
        assert inventory.get_page_title() == "Products", \
            "Expected to land on 'Products' page after login"

        # LESSON 16 – Manual screenshot on success
        login_page.take_screenshot("lesson11_valid_login_success")

    # ----------------------------------------------------------------
    # TEST 2 – Locked Out User
    # ----------------------------------------------------------------
    def test_locked_out_user_sees_error(self, driver):
        """
        GIVEN I open the login page
        WHEN  I log in as a locked_out_user
        THEN  I should see an error message about being locked out
        """
        login_page = LoginPage(driver)
        login_page.open()

        login_page.login(
            Users.LOCKED_OUT["username"],
            Users.LOCKED_OUT["password"]
        )

        # ASSERT error is shown
        assert login_page.is_error_displayed(), "Error banner should be visible"
        error_text = login_page.get_error_message()
        assert Messages.LOGIN_ERROR_LOCKED in error_text, \
            f"Expected locked-out error, got: {error_text}"

        login_page.take_screenshot("lesson12_locked_out_error")

    # ----------------------------------------------------------------
    # TEST 3 – Wrong Credentials
    # ----------------------------------------------------------------
    def test_invalid_credentials_shows_error(self, driver):
        """
        GIVEN I open the login page
        WHEN  I enter a wrong username and password
        THEN  I should see a credentials mismatch error
        """
        login_page = LoginPage(driver)
        login_page.open()

        login_page.login(
            Users.INVALID["username"],
            Users.INVALID["password"]
        )

        assert login_page.is_error_displayed()
        error_text = login_page.get_error_message()
        assert Messages.LOGIN_ERROR_INVALID in error_text

    # ----------------------------------------------------------------
    # TEST 4 – Empty Fields
    # ----------------------------------------------------------------
    def test_empty_username_shows_error(self, driver):
        """
        GIVEN the login page is open
        WHEN  I click Login without filling any field
        THEN  I should see a validation error
        """
        login_page = LoginPage(driver)
        login_page.open()

        login_page.click_login()  # click without entering anything

        assert login_page.is_error_displayed(), "Validation error should appear"

    # ----------------------------------------------------------------
    # TEST 5 – Logo visibility (sanity check)
    # ----------------------------------------------------------------
    def test_login_page_logo_is_visible(self, driver):
        """Page loads correctly and shows the Swag Labs logo."""
        login_page = LoginPage(driver)
        login_page.open()

        assert login_page.is_logo_visible(), "Swag Labs logo should be visible"
