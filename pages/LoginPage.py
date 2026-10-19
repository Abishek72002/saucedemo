from base.BasePage import BasePage
from selenium.webdriver.common.by import By


class LoginPage(BasePage):
    USERNAME=(By.CSS_SELECTOR,"#user-name")
    PASSWORD=(By.CSS_SELECTOR,"#password")
    LOGIN_BUTTON=(By.CSS_SELECTOR,"#login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self,username,password):
        self.send_keys(self.USERNAME, username)
        self.send_keys(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_current_url_after(self,text):
        current_url_text = self.wait_for_url_contains(text)
        return current_url_text

    def get_error_message(self):
        error_text = self.get_text(self.ERROR_MESSAGE)
        return error_text