import json
from pathlib import Path
from base_test import BaseTest
from pages.login_page import LoginPage

def load_test_data():
    file_path = Path(__file__).parent.parent / "test_data" / "LoginTestData.json"
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_config():
    config_path = Path(__file__).parent.parent / "config" / "config.json"
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)

class TestLogin(BaseTest):

    def test_valid_login(self):
        test_data = load_test_data()
        config = load_config()

        email = test_data["Admin"]["email"]
        password = test_data["Admin"]["password"]
        base_url = config["base_url"]

        self.page.goto(base_url)

        login_page = LoginPage(self.page)
        login_page.login(email, password)

        self.page.wait_for_selector("h4:text('Dashboard')")
        heading = self.page.locator("h4").inner_text()
        assert "Dashboard" in heading
