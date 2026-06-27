# pages/cart_page.py
# ===========================================================
# LESSON 18 – Cart Page Object
# ===========================================================

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """
    Represents the Shopping Cart page.
    URL: https://www.saucedemo.com/cart.html
    """

    # ----------------------------------------------------------------
    # LOCATORS
    # ----------------------------------------------------------------
    PAGE_TITLE        = (By.CLASS_NAME, "title")             # "Your Cart"
    CART_ITEMS        = (By.CLASS_NAME, "cart_item")         # all items in cart
    ITEM_NAMES        = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES       = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTONS    = (By.CSS_SELECTOR, "button[id^='remove']")
    CHECKOUT_BUTTON   = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    # ----------------------------------------------------------------
    # ACTIONS
    # ----------------------------------------------------------------

    def open(self):
        self.navigate_to("/cart.html")
        return self

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    def get_cart_item_names(self):
        """Return list of product names currently in the cart."""
        elements = self.find_elements(self.ITEM_NAMES)
        return [el.text for el in elements]

    def get_cart_item_count(self):
        """Return how many items are in the cart."""
        return len(self.find_elements(self.CART_ITEMS))

    def remove_first_item(self):
        """Click Remove on the first cart item."""
        buttons = self.find_elements(self.REMOVE_BUTTONS)
        buttons[0].click()
        return self

    def click_checkout(self):
        """Proceed to checkout."""
        self.click(self.CHECKOUT_BUTTON)

    def continue_shopping(self):
        """Go back to the products page."""
        self.click(self.CONTINUE_SHOPPING)
