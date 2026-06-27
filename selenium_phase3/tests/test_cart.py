# tests/test_cart.py
# ===========================================================
# LESSON 16 & 17 – Cart Tests
#
# Concepts:
#   • End-to-end flow across multiple pages
#   • Asserting item names inside cart
#   • Removing items from cart
# ===========================================================

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.test_data import Users, Products


class TestCart:
    """Lesson 16-17 – Shopping Cart test suite"""

    def _login_and_go_to_cart(self, driver, products=None):
        """Helper: login, add products, open cart."""
        login = LoginPage(driver)
        login.open()
        login.login(Users.STANDARD["username"], Users.STANDARD["password"])

        inventory = InventoryPage(driver)
        if products:
            for p in products:
                inventory.add_item_by_name(p)

        inventory.go_to_cart()
        return CartPage(driver)

    # ----------------------------------------------------------------
    # TEST 1 – Cart page title
    # ----------------------------------------------------------------
    def test_cart_page_title_is_your_cart(self, driver):
        cart = self._login_and_go_to_cart(driver)
        assert cart.get_page_title() == "Your Cart"

    # ----------------------------------------------------------------
    # TEST 2 – Added product appears in cart
    # ----------------------------------------------------------------
    def test_added_product_appears_in_cart(self, driver):
        """
        GIVEN I add 'Sauce Labs Backpack' to cart
        WHEN  I open the cart
        THEN  the backpack should be listed
        """
        cart = self._login_and_go_to_cart(
            driver, [Products.SAUCE_LABS_BACKPACK]
        )

        items = cart.get_cart_item_names()
        assert Products.SAUCE_LABS_BACKPACK in items, \
            f"Backpack not found in cart. Cart contains: {items}"

        cart.take_screenshot("lesson16_product_in_cart")

    # ----------------------------------------------------------------
    # TEST 3 – Cart shows correct count
    # ----------------------------------------------------------------
    def test_cart_shows_two_items(self, driver):
        cart = self._login_and_go_to_cart(driver, [
            Products.SAUCE_LABS_BACKPACK,
            Products.SAUCE_LABS_BIKE_LIGHT
        ])

        assert cart.get_cart_item_count() == 2

    # ----------------------------------------------------------------
    # TEST 4 – Remove item from cart
    # ----------------------------------------------------------------
    def test_remove_item_from_cart(self, driver):
        """
        GIVEN the cart has one item
        WHEN  I click Remove
        THEN  the cart should be empty
        """
        cart = self._login_and_go_to_cart(
            driver, [Products.SAUCE_LABS_BACKPACK]
        )

        assert cart.get_cart_item_count() == 1
        cart.remove_first_item()

        # After removal, no cart items should exist
        # (we can't call find_elements on an empty list safely, use try/except)
        try:
            count = cart.get_cart_item_count()
        except Exception:
            count = 0

        assert count == 0, "Cart should be empty after removing the only item"
        cart.take_screenshot("lesson17_item_removed_from_cart")

    # ----------------------------------------------------------------
    # TEST 5 – Continue Shopping goes back to inventory
    # ----------------------------------------------------------------
    def test_continue_shopping_returns_to_inventory(self, driver):
        cart = self._login_and_go_to_cart(driver)
        cart.continue_shopping()

        inventory = InventoryPage(driver)
        assert inventory.get_page_title() == "Products"
