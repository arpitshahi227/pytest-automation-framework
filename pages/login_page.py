from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    USER = (By.ID, "username")
    PASS = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH = (By.ID, "flash")

    def go(self, base):
        self.open(f"{base}/login")

    def login(self, username, password):
        self.send_keys(self.USER, username)
        self.send_keys(self.PASS, password)
        self.click(self.SUBMIT)

    def get_flash(self):
        return self.find(self.FLASH).text