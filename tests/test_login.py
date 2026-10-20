import pytest
import json
from pages.LoginPage import LoginPage
from utilities.readTestData import get_test_data
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "test_data" / "login_data.json"

def load_logins():
    with open(DATA_FILE) as f:
        data = json.load(f)
    return [
        (entry["username"], entry["password"], entry["expected_error"])
        for entry in data
        if entry["test_case"] == "invalid_login"
    ]


class TestLogin:
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.login
    def test_valid_login(self, setup):
        self.driver = setup
        self.login = LoginPage(self.driver)
        data = get_test_data("login_data.json")
        for entry in data:
            if entry["test_case"] == "valid_login":
                self.login.login(entry["username"], entry["password"])
                break
        actual_url = self.login.get_current_url_after("inventory.html")
        assert "inventory.html" in actual_url

    @pytest.mark.regression
    @pytest.mark.login
    @pytest.mark.parametrize("username, password, expected_error", load_logins())
    def test_invalid_login(self, setup, username, password, expected_error):
        self.driver = setup
        self.login = LoginPage(self.driver)
        self.login.login(username, password)
        error_message = self.login.get_error_message()
        assert expected_error in error_message