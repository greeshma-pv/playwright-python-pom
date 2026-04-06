from pages.checkout_page import CheckoutPage


class TestCheckout:

    def test_checkout_page_loads(self, checkout_ready: CheckoutPage):
        """Checkout step one should load"""
        checkout_ready.verify_checkout_page_loaded()

    def test_complete_order_successfully(self, checkout_ready: CheckoutPage):
        """Full checkout flow should show thank you message"""
        checkout_ready.complete_checkout("Greeshma", "PV", "560001")
        checkout_ready.verify_order_complete()

    def test_empty_firstname_shows_error(self, checkout_ready: CheckoutPage):
        """Empty first name should show error"""
        checkout_ready.fill_checkout_info("", "PV", "560001")
        checkout_ready.click_continue()
        checkout_ready.verify_error_message("First Name is required")

    def test_empty_postal_shows_error(self, checkout_ready: CheckoutPage):
        """Empty postal code should show error"""
        checkout_ready.fill_checkout_info("Greeshma", "PV", "")
        checkout_ready.click_continue()
        checkout_ready.verify_error_message("Postal Code is required")