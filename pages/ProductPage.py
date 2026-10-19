from selenium.webdriver.support.select import Select
from base.BasePage import BasePage
from selenium.webdriver.common.by import By
class ProductPage(BasePage):
    PRODUCT_NAME = (By.XPATH, "//div[@data-test='inventory-item-name']")
    PRODUCT_DESCRIPTION = (By.XPATH, "//div[@data-test='inventory-item-desc']")
    PRODUCT_PRICE = (By.XPATH, "//div[@data-test='inventory-item-price']")
    ADD_TO_CART = (By.ID, "add-to-cart")
    BACK_TO_PRODUCT = (By.ID, "back-to-products")

    def __init__(self, driver):
        super().__init__(driver)

    def get_product_name(self):
        product_name = self.get_text(self.PRODUCT_NAME)
        return product_name

    def get_product_description(self):
        product_description = self.get_text(self.PRODUCT_DESCRIPTION)
        return product_description

    def click_add_to_cart(self):
        self.click(self.ADD_TO_CART)

    def click_back_to_products(self):
        self.click(self.BACK_TO_PRODUCT)