import pytest
from playwright.sync_api import Page
from pages.todo_page import TodoPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


# ── Todo fixtures ──────────────────────────────
@pytest.fixture
def todo_page(page: Page) -> TodoPage:
    todo = TodoPage(page)
    todo.navigate()
    return todo


# ── Sauce Demo fixtures ────────────────────────
@pytest.fixture
def login_page(page: Page) -> LoginPage:
    lp = LoginPage(page)
    lp.navigate()
    return lp


@pytest.fixture
def logged_in_products(page: Page) -> ProductsPage:
    """Returns ProductsPage already logged in as standard user"""
    lp = LoginPage(page)
    lp.navigate()
    lp.login_as_standard_user()
    return ProductsPage(page)


@pytest.fixture
def cart_with_item(page: Page) -> CartPage:
    """Returns CartPage with one item already added"""
    lp = LoginPage(page)
    lp.navigate()
    lp.login_as_standard_user()
    pp = ProductsPage(page)
    pp.add_first_product()
    pp.go_to_cart()
    return CartPage(page)


@pytest.fixture
def checkout_ready(page: Page) -> CheckoutPage:
    """Returns CheckoutPage ready to fill info"""
    lp = LoginPage(page)
    lp.navigate()
    lp.login_as_standard_user()
    pp = ProductsPage(page)
    pp.add_first_product()
    pp.go_to_cart()
    CartPage(page).proceed_to_checkout()
    return CheckoutPage(page)