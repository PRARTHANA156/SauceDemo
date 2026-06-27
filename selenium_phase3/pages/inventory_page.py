# pages/inventory_page.py
# ===========================================================
# LESSON 17 – More Locators: XPath & CSS Selectors
# ===========================================================

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """
    Represents the Products page after successful login.
    URL: https://www.saucedemo.com/inventory.html
    """

    # ----------------------------------------------------------------
    # LOCATORS
    # ----------------------------------------------------------------
    PAGE_TITLE        = (By.CLASS_NAME, "title")                       # "Products"
    INVENTORY_ITEMS   = (By.CLASS_NAME, "inventory_item")              # all product cards
    ITEM_NAMES        = (By.CLASS_NAME, "inventory_item_name")         # product names
    ITEM_PRICES       = (By.CLASS_NAME, "inventory_item_price")        # prices
    ADD_TO_CART_BTNS  = (By.CSS_SELECTOR, "button[id^='add-to-cart']") # all Add buttons
    CART_BADGE        = (By.CLASS_NAME, "shopping_cart_badge")         # red number on cart
    CART_ICON         = (By.CLASS_NAME, "shopping_cart_link")          # cart icon (top right)
    SORT_DROPDOWN     = (By.CLASS_NAME, "product_sort_container")      # sort <select>
    BURGER_MENU       = (By.ID, "react-burger-menu-btn")               # ☰ menu
    LOGOUT_LINK       = (By.ID, "logout_sidebar_link")                 # Logout

    # ----------------------------------------------------------------
    # ACTIONS
    # ----------------------------------------------------------------

    def open(self):
        """Go directly to inventory page (must already be logged in)."""
        self.navigate_to("/inventory.html")
        return self

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    def get_all_product_names(self):
        """Return a list of all product name strings on the page."""
        elements = self.find_elements(self.ITEM_NAMES)
        return [el.text for el in elements]

    def get_all_prices(self):
        """Return a list of all price strings, e.g. ['$29.99', '$9.99', ...]"""
        elements = self.find_elements(self.ITEM_PRICES)
        return [el.text for el in elements]

    def add_first_item_to_cart(self):
        """Click the 'Add to cart' button on the first product."""
        buttons = self.find_elements(self.ADD_TO_CART_BTNS)
        buttons[0].click()
        return self

    def add_item_by_name(self, product_name):
        """
        Find a product by its name, then click its Add to Cart button.
        Uses XPath to locate the button relative to the product name.
        """
        # XPath Explained:
        # //div[text()='<name>']           → find a <div> with that exact text
        # /ancestor::div[@class='inventory_item']  → go up to the product card
        # //button[contains(@id,'add-to-cart')]    → find the button inside it
        xpath = (
            f"//div[text()='{product_name}']"
            "/ancestor::div[@class='inventory_item']"
            "//button[contains(@id,'add-to-cart')]"
        )
        self.click((By.XPATH, xpath))
        return self

    def get_cart_count(self):
        """Return the number shown on the cart badge (as integer)."""
        if self.is_displayed(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def go_to_cart(self):
        """Click the shopping cart icon."""
        self.click(self.CART_ICON)

    def sort_products(self, option_value):
        """
        Sort the product list.
        option_value options:
          'az'    → Name (A to Z)
          'za'    → Name (Z to A)
          'lohi'  → Price (low to high)
          'hilo'  → Price (high to low)
        """
        from selenium.webdriver.support.ui import Select
        dropdown = self.find_element(self.SORT_DROPDOWN)
        Select(dropdown).select_by_value(option_value)
        return self

    def logout(self):
        """Open the burger menu and click Logout."""
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_LINK)
