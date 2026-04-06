from playwright.sync_api import Page, expect


class ProductsPage:
    """
    Page Object for Sauce Demo Products/Inventory Page
    """

    def __init__(self, page: Page):
        self.page = page

        # ── Locators ──────────────────────────
        self.page_title        = page.locator(".title")
        self.product_items     = page.locator(".inventory_item")
        self.sort_dropdown     = page.locator(".product_sort_container")
        self.cart_icon         = page.locator(".shopping_cart_link")
        self.cart_badge        = page.locator(".shopping_cart_badge")

    # ── Actions ───────────────────────────────
    def add_product_to_cart(self, product_name: str):
        """Add a specific product by name to cart"""
        product = self.page.locator(".inventory_item").filter(
            has_text=product_name
        )
        product.get_by_role("button", name="Add to cart").click()

    def add_first_product(self):
        """Add the first product in the list to cart"""
        self.product_items.first.get_by_role(
            "button", name="Add to cart"
        ).click()

    def go_to_cart(self):
        self.cart_icon.click()

    def sort_by(self, option: str):
        """Sort options: 'az', 'za', 'lohi', 'hilo'"""
        self.sort_dropdown.select_option(option)

    def get_product_count(self) -> int:
        return self.product_items.count()

    def get_cart_count(self) -> str:
        return self.cart_badge.inner_text()

    # ── Assertions ────────────────────────────
    def verify_page_loaded(self):
        expect(self.page_title).to_have_text("Products")

    def verify_cart_badge_count(self, count: str):
        expect(self.cart_badge).to_have_text(count)

    def verify_product_visible(self, product_name: str):
        expect(self.page.get_by_text(product_name)).to_be_visible()