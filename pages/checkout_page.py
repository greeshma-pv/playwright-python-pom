from playwright.sync_api import Page, expect


class CheckoutPage:
    """
    Page Object for Sauce Demo Checkout Pages
    """

    def __init__(self, page: Page):
        self.page = page

        # ── Locators ──────────────────────────
        self.first_name_input  = page.locator("[data-test='firstName']")
        self.last_name_input   = page.locator("[data-test='lastName']")
        self.postal_code_input = page.locator("[data-test='postalCode']")
        self.continue_button   = page.locator("[data-test='continue']")
        self.finish_button     = page.locator("[data-test='finish']")
        self.cancel_button     = page.locator("[data-test='cancel']")
        self.success_message   = page.locator(".complete-header")
        self.error_message     = page.locator("[data-test='error']")
        self.total_label       = page.locator(".summary_total_label")

    # ── Actions ───────────────────────────────
    def fill_checkout_info(self, first: str, last: str, postal: str):
        self.first_name_input.fill(first)
        self.last_name_input.fill(last)
        self.postal_code_input.fill(postal)

    def click_continue(self):
        self.continue_button.click()

    def click_finish(self):
        self.finish_button.click()

    def click_cancel(self):
        self.cancel_button.click()

    def complete_checkout(self, first: str, last: str, postal: str):
        """Full checkout flow in one method"""
        self.fill_checkout_info(first, last, postal)
        self.click_continue()
        self.click_finish()

    # ── Assertions ────────────────────────────
    def verify_checkout_page_loaded(self):
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/checkout-step-one.html"
        )

    def verify_order_complete(self):
        expect(self.success_message).to_have_text("Thank you for your order!")

    def verify_error_message(self, message: str):
        expect(self.error_message).to_contain_text(message)

    def get_total(self) -> str:
        return self.total_label.inner_text()