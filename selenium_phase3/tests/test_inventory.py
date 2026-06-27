# tests/test_inventory.py
# ===========================================================
# LESSON 13, 14, 15 – Inventory / Products Page Tests
#
# Concepts:
#   • Using multiple Page Objects together
#   • Pytest parametrize (run one test with many inputs)
#   • Asserting lists (all products visible, prices correct)
#   • Sorting
# ===========================================================

import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.test_data import Users, Products


class TestInventory:
    """
    Lesson 13-15 – Test Suite: Product listing & interactions
    """

    # ----------------------------------------------------------------
    # Shared helper: login before product tests
    # (We log in here so each test starts on the inventory page)
    # ----------------------------------------------------------------
    def _login(self, driver):
        """Helper: navigate and login as standard user."""
        login = LoginPage(driver)
        login.open()
        login.login(Users.STANDARD["username"], Users.STANDARD["password"])
        return InventoryPage(driver)

    # ----------------------------------------------------------------
    # TEST 1 – Products are listed on the page
    # ----------------------------------------------------------------
    def test_six_products_are_displayed(self, driver):
        """
        GIVEN I am logged in
        WHEN  I view the inventory page
        THEN  I should see exactly 6 products
        """
        inventory = self._login(driver)

        product_names = inventory.get_all_product_names()
        assert len(product_names) == 6, \
            f"Expected 6 products, found {len(product_names)}"

        inventory.take_screenshot("lesson13_inventory_six_products")

    # ----------------------------------------------------------------
    # TEST 2 – Specific product exists (parametrize = run multiple times)
    # ----------------------------------------------------------------
    @pytest.mark.parametrize("product_name", [
        Products.SAUCE_LABS_BACKPACK,
        Products.SAUCE_LABS_BIKE_LIGHT,
        Products.SAUCE_LABS_BOLT_TSHIRT,
    ])
    def test_product_is_in_listing(self, driver, product_name):
        """
        LESSON 14 – Parametrize
        This one test method runs 3 TIMES, once per product above.
        Instead of writing 3 separate tests, we reuse the same logic.
        """
        inventory = self._login(driver)
        names = inventory.get_all_product_names()
        assert product_name in names, \
            f"'{product_name}' not found on page. Available: {names}"

    # ----------------------------------------------------------------
    # TEST 3 – Add one item to cart, badge shows "1"
    # ----------------------------------------------------------------
    def test_add_item_updates_cart_badge(self, driver):
        """
        GIVEN I am on the inventory page
        WHEN  I click 'Add to cart' on a product
        THEN  the cart badge should show 1
        """
        inventory = self._login(driver)

        assert inventory.get_cart_count() == 0, "Cart should start empty"

        inventory.add_item_by_name(Products.SAUCE_LABS_BACKPACK)

        assert inventory.get_cart_count() == 1, "Cart badge should show 1"
        inventory.take_screenshot("lesson14_add_to_cart_badge")

    # ----------------------------------------------------------------
    # TEST 4 – Add multiple items, cart count matches
    # ----------------------------------------------------------------
    def test_add_two_items_cart_badge_shows_two(self, driver):
        inventory = self._login(driver)

        inventory.add_item_by_name(Products.SAUCE_LABS_BACKPACK)
        inventory.add_item_by_name(Products.SAUCE_LABS_BIKE_LIGHT)

        assert inventory.get_cart_count() == 2

    # ----------------------------------------------------------------
    # TEST 5 – Sort by Price: Low to High
    # ----------------------------------------------------------------
    def test_sort_by_price_low_to_high(self, driver):
        """
        LESSON 15 – XPath locator + Select dropdown
        Sort products and verify prices are in ascending order.
        """
        inventory = self._login(driver)
        inventory.sort_products("lohi")  # low to high

        prices = inventory.get_all_prices()
        # Convert "$9.99" → 9.99
        numeric = [float(p.replace("$", "")) for p in prices]

        assert numeric == sorted(numeric), \
            f"Prices not in ascending order: {prices}"

        inventory.take_screenshot("lesson15_sort_low_to_high")

    # ----------------------------------------------------------------
    # TEST 6 – Sort by Name: Z to A
    # ----------------------------------------------------------------
    def test_sort_by_name_z_to_a(self, driver):
        inventory = self._login(driver)
        inventory.sort_products("za")

        names = inventory.get_all_product_names()
        assert names == sorted(names, reverse=True), \
            f"Names not in Z→A order: {names}"
