from playwright.sync_api import Page, expect


class CartPage:
    """
    Page Object for Sauce Demo Cart Page
    """

    def __init__(self, page: Page):
        self.page = page

        # ── Locators ──────────────────────────
        self.cart_items        = page.locator(".cart_item")
        self.checkout_button   = page.locator("[data-test='checkout']")
        self.continue_shopping = page.locator("[data-test='continue-shopping']")
        self.remove_buttons    = page.locator("[data-test^='remove']")

    # ── Actions ───────────────────────────────
    def remove_item(self, product_name: str):
        """Remove a specific product from cart"""
        item = self.page.locator(".cart_item").filter(has_text=product_name)
        item.get_by_role("button", name="Remove").click()

    def proceed_to_checkout(self):
        self.checkout_button.click()

    def continue_shopping_action(self):
        self.continue_shopping.click()

    # ── Assertions ────────────────────────────
    def verify_cart_page_loaded(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/cart.html")

    def verify_item_in_cart(self, product_name: str):
        expect(self.page.get_by_text(product_name)).to_be_visible()

    def verify_cart_count(self, count: int):
        expect(self.cart_items).to_have_count(count)

    def verify_item_removed(self, product_name: str):
        expect(self.page.get_by_text(product_name)).not_to_be_visible()