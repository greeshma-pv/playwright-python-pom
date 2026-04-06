from pages.products_page import ProductsPage


class TestProducts:

    def test_products_page_loaded(self, logged_in_products: ProductsPage):
        """After login products page should show correctly"""
        logged_in_products.verify_page_loaded()

    def test_six_products_displayed(self, logged_in_products: ProductsPage):
        """Inventory should show 6 products"""
        assert logged_in_products.get_product_count() == 6

    def test_add_product_to_cart(self, logged_in_products: ProductsPage):
        """Adding product should update cart badge"""
        logged_in_products.add_product_to_cart("Sauce Labs Backpack")
        logged_in_products.verify_cart_badge_count("1")

    def test_add_multiple_products(self, logged_in_products: ProductsPage):
        """Adding two products should show badge count 2"""
        logged_in_products.add_product_to_cart("Sauce Labs Backpack")
        logged_in_products.add_product_to_cart("Sauce Labs Bike Light")
        logged_in_products.verify_cart_badge_count("2")

    def test_sort_by_price_low_to_high(self, logged_in_products: ProductsPage):
        """Sort dropdown should work"""
        logged_in_products.sort_by("lohi")
        logged_in_products.verify_page_loaded()