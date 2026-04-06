from playwright.sync_api import Page, expect


class LoginPage:
    """
    Page Object for Sauce Demo Login Page
    URL: https://www.saucedemo.com
    """

    def __init__(self, page: Page):
        self.page = page

        # ── Locators ──────────────────────────
        self.username_input    = page.locator("#user-name")
        self.password_input    = page.locator("#password")
        self.login_button      = page.locator("#login-button")
        self.error_message     = page.locator("[data-test='error']")

    # ── Navigation ────────────────────────────
    def navigate(self):
        self.page.goto("https://www.saucedemo.com")

    # ── Actions ───────────────────────────────
    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def login_as_standard_user(self):
        self.login("standard_user", "secret_sauce")

    def login_as_locked_user(self):
        self.login("locked_out_user", "secret_sauce")

    # ── Assertions ────────────────────────────
    def verify_login_success(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")

    def verify_error_message(self, message: str):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(message)