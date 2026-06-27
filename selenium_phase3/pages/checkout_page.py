# pages/checkout_page.py
# ===========================================================
# LESSON 19 – Checkout Page Object (multi-step form)
# ===========================================================

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """
    Represents the Checkout Step One page (personal info form).
    URL: https://www.saucedemo.com/checkout-step-one.html
    """

    # ----------------------------------------------------------------
    # LOCATORS – Step 1 (fill in your info)
    # ----------------------------------------------------------------
    FIRST_NAME     = (By.ID, "first-name")
    LAST_NAME      = (By.ID, "last-name")
    POSTAL_CODE    = (By.ID, "postal-code")
    CONTINUE_BTN   = (By.ID, "continue")
    ERROR_MSG      = (By.CSS_SELECTOR, "[data-test='error']")

    # LOCATORS – Step 2 (review order)
    SUMMARY_ITEMS   = (By.CLASS_NAME, "cart_item")
    ITEM_TOTAL      = (By.CLASS_NAME, "summary_subtotal_label")
    TAX             = (By.CLASS_NAME, "summary_tax_label")
    TOTAL           = (By.CLASS_NAME, "summary_total_label")
    FINISH_BTN      = (By.ID, "finish")

    # LOCATORS – Confirmation page
    CONFIRMATION_HEADER = (By.CLASS_NAME, "complete-header")
    CONFIRMATION_TEXT   = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BTN       = (By.ID, "back-to-products")

    # ----------------------------------------------------------------
    # ACTIONS – Step 1
    # ----------------------------------------------------------------

    def fill_info(self, first_name, last_name, postal_code):
        """Fill in the checkout information form."""
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)
        return self

    def click_continue(self):
        self.click(self.CONTINUE_BTN)
        return self

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)

    # ----------------------------------------------------------------
    # ACTIONS – Step 2
    # ----------------------------------------------------------------

    def get_item_total(self):
        """Return the 'Item total' label text, e.g. 'Item total: $29.99'"""
        return self.get_text(self.ITEM_TOTAL)

    def get_total(self):
        """Return the final total label text."""
        return self.get_text(self.TOTAL)

    def click_finish(self):
        """Complete the order."""
        self.click(self.FINISH_BTN)
        return self

    # ----------------------------------------------------------------
    # ACTIONS – Confirmation
    # ----------------------------------------------------------------

    def get_confirmation_header(self):
        return self.get_text(self.CONFIRMATION_HEADER)

    def click_back_home(self):
        self.click(self.BACK_HOME_BTN)
