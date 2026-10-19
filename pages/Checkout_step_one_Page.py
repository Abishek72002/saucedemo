from selenium.webdriver.common.by import By
from base.BasePage import BasePage


class CheckoutStepOne(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")

    def __init__(self, driver):
        super().__init__(driver)

    def enter_details(self, firstname, lastname, postalcode):
        self.send_keys(self.FIRST_NAME, firstname)
        self.send_keys(self.LAST_NAME, lastname)
        self.send_keys(self.POSTAL_CODE, postalcode)

    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)