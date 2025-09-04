from selenium.webdriver.common.by import By
from .base_page import BasePage

class DashboardPage(BasePage):
    HEADER = (By.TAG_NAME, "h2")

    def heading_text(self):
        return self.find(self.HEADER).text