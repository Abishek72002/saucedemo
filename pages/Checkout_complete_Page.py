from selenium.webdriver.common.by import By
from base.BasePage import BasePage


class CheckoutComplete(BasePage):
    ACKNOWLEDGE_MESSAGE = (By.XPATH, "//h2[@class='complete-header']")
    BACK_HOME = (By.ID, "back-to-products")

    def __init__(self, driver):
        super().__init__(driver)

    def get_acknowledge_message(self):
        text = self.get_text(self.ACKNOWLEDGE_MESSAGE)
        return text

    def hit_back_home(self):
        self.click(self.BACK_HOME)