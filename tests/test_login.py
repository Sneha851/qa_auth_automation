import pytest
from pages.login_page import LoginPage
from utils.data_reader import read_csv

data = read_csv("tests/data/login_data.csv")


@pytest.mark.usefixtures("init_driver")
class TestLogin:

    @pytest.mark.parametrize("username,password,expected", data)
    def test_login(self, username, password, expected):
        login = LoginPage(self.driver)
        login.login(username, password)

        if expected == "success":
            assert "Dashboard" in self.driver.title
        else:
            assert login.get_error_message() != ""
