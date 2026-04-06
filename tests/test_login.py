from pages.login_page import LoginPage


class TestLogin:

    def test_valid_login(self, login_page: LoginPage):
        """Standard user should land on inventory page"""
        login_page.login_as_standard_user()
        login_page.verify_login_success()

    def test_invalid_username(self, login_page: LoginPage):
        """Wrong username should show error"""
        login_page.login("wrong_user", "secret_sauce")
        login_page.verify_error_message("Username and password do not match")

    def test_empty_username(self, login_page: LoginPage):
        """Empty username should show error"""
        login_page.login("", "secret_sauce")
        login_page.verify_error_message("Username is required")

    def test_empty_password(self, login_page: LoginPage):
        """Empty password should show error"""
        login_page.login("standard_user", "")
        login_page.verify_error_message("Password is required")

    def test_locked_out_user(self, login_page: LoginPage):
        """Locked user should see specific error"""
        login_page.login_as_locked_user()
        login_page.verify_error_message("Sorry, this user has been locked out")