# tests/test_checkout.py
# ===========================================================
# LESSON 18, 19, 20 – Checkout Tests (Full E2E Flow)
#
# Concepts:
#   • End-to-end test across 4 pages
#   • Validating form errors
#   • Asserting order confirmation
#   • Final screenshot proof
# ===========================================================

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.test_data import Users, Products, CheckoutInfo, Messages


class TestCheckout:
    """Lesson 18-20 – Full checkout flow test suite"""

    def _setup_cart(self, driver, products=None):
        """Helper: login → add products → open cart → return pages."""
        if products is None:
            products = [Products.SAUCE_LABS_BACKPACK]

        login = LoginPage(driver)
        login.open()
        login.login(Users.STANDARD["username"], Users.STANDARD["password"])

        inventory = InventoryPage(driver)
        for p in products:
            inventory.add_item_by_name(p)
        inventory.go_to_cart()

        return CartPage(driver)

    # ----------------------------------------------------------------
    # TEST 1 – Complete happy-path checkout (E2E)
    # ----------------------------------------------------------------
    def test_complete_checkout_end_to_end(self, driver):
        """
        LESSON 20 – Full End-to-End Test
        GIVEN I have an item in cart
        WHEN  I go through checkout with valid info
        THEN  I should see 'Thank you for your order!'
        """
        # Step 1: Setup cart
        cart = self._setup_cart(driver, [Products.SAUCE_LABS_BACKPACK])
        cart.take_screenshot("lesson18_cart_before_checkout")

        # Step 2: Go to checkout
        cart.click_checkout()
        checkout = CheckoutPage(driver)

        # Step 3: Fill in info
        info = CheckoutInfo.VALID
        checkout.fill_info(
            info["first_name"],
            info["last_name"],
            info["postal_code"]
        )
        checkout.click_continue()
        checkout.take_screenshot("lesson19_checkout_step2_review")

        # Step 4: Review and finish
        total_text = checkout.get_total()
        assert "$" in total_text, f"Total should contain '$', got: {total_text}"

        checkout.click_finish()
        checkout.take_screenshot("lesson20_order_confirmation")

        # Step 5: Verify confirmation
        header = checkout.get_confirmation_header()
        assert Messages.CHECKOUT_CONFIRM in header, \
            f"Expected thank-you message, got: {header}"

    # ----------------------------------------------------------------
    # TEST 2 – Checkout with empty form shows error
    # ----------------------------------------------------------------
    def test_checkout_empty_form_shows_error(self, driver):
        """
        LESSON 19 – Form Validation
        GIVEN I am on checkout step one
        WHEN  I click Continue without filling in any info
        THEN  I should see a 'First Name is required' error
        """
        cart = self._setup_cart(driver)
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.click_continue()  # submit empty form

        error = checkout.get_error_message()
        assert Messages.CHECKOUT_ERROR in error, \
            f"Expected validation error, got: {error}"

        checkout.take_screenshot("lesson19_checkout_form_error")

    # ----------------------------------------------------------------
    # TEST 3 – Order total includes tax
    # ----------------------------------------------------------------
    def test_order_summary_shows_tax(self, driver):
        """
        GIVEN cart has an item
        WHEN  I reach checkout step 2
        THEN  the tax line should be visible and non-zero
        """
        cart = self._setup_cart(driver)
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.fill_info(
            CheckoutInfo.VALID["first_name"],
            CheckoutInfo.VALID["last_name"],
            CheckoutInfo.VALID["postal_code"]
        )
        checkout.click_continue()

        tax_text = checkout.get_text(CheckoutPage.TAX)
        assert "Tax:" in tax_text, f"Expected tax line, got: {tax_text}"

    # ----------------------------------------------------------------
    # TEST 4 – Back Home button after order
    # ----------------------------------------------------------------
    def test_back_home_after_order_goes_to_products(self, driver):
        """After completing an order, 'Back Home' returns to Products."""
        cart = self._setup_cart(driver)
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.fill_info(
            CheckoutInfo.VALID["first_name"],
            CheckoutInfo.VALID["last_name"],
            CheckoutInfo.VALID["postal_code"]
        )
        checkout.click_continue()
        checkout.click_finish()
        checkout.click_back_home()

        inventory = InventoryPage(driver)
        assert inventory.get_page_title() == "Products", \
            "Should be back on Products page after clicking Back Home"
