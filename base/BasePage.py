from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class BasePage:

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click(self,locator):
        self.wait.until(ec.element_to_be_clickable(locator)).click()

    def send_keys(self,locator,text):
        self.wait.until(ec.visibility_of_element_located(locator)).send_keys(text)

    def get_text(self,locator):
        text = self.wait.until(ec.visibility_of_element_located(locator)).text
        return text

    def wait_for_url_contains(self,text):
        self.wait.until(ec.url_contains(text))
        return self.driver.current_url

    def get_element(self, locator):
        web_element = self.wait.until(ec.visibility_of_element_located(locator))
        return web_element

    def get_elements(self,locator):
        elements = self.wait.until(ec.visibility_of_all_elements_located(locator))
        return elements