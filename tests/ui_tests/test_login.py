import pytest
from pages.login_page import LoginPage


@pytest.mark.ui
class TestLogin:
    def test_successful_login(self, driver, env, test_data):
        lp = LoginPage(driver)
        lp.go(env["ui_base"])
        lp.login(test_data["login"]["username"], test_data["login"]["password"])
        # assert success message part
        assert "You logged into a secure area" in lp.get_flash()