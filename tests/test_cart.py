from pages.cart_page import CartPage


class TestCart:

    def test_cart_page_loads(self, cart_with_item: CartPage):
        """Cart page should load correctly"""
        cart_with_item.verify_cart_page_loaded()

    def test_item_present_in_cart(self, cart_with_item: CartPage):
        """Added item should appear in cart"""
        cart_with_item.verify_item_in_cart("Sauce Labs Backpack")

    def test_cart_shows_one_item(self, cart_with_item: CartPage):
        """Cart should have exactly 1 item"""
        cart_with_item.verify_cart_count(1)

    def test_remove_item_from_cart(self, cart_with_item: CartPage):
        """Removing item should empty the cart"""
        cart_with_item.remove_item("Sauce Labs Backpack")
        cart_with_item.verify_cart_count(0)