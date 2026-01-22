import pytest
from pages.login_page import LoginPage


@pytest.mark.usefixtures("init_driver")
class TestForgot:

    def test_forgot_password(self):
        login = LoginPage(self.driver)
        login.click_forgot_password()
        login.reset_password("test@example.com")

        assert "Password reset link sent" in self.driver.page_source
