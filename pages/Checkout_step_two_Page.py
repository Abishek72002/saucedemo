from selenium.webdriver.common.by import By
from base.BasePage import BasePage


class CheckoutStepTwo(BasePage):
    PRODUCTS_NAMES = (By.XPATH, "//div[@class='inventory_item_name']")
    ITEM_PRICES = (By.XPATH,"//div[@class='inventory_item_price']")
    ITEM_TOTAL = (By.XPATH, "//div[@class='summary_subtotal_label']")
    FINISH_BUTTON = (By.ID, "finish")

    def __init__(self, driver):
        super().__init__(driver)

    def get_products_in_cart(self):
        products = self.get_elements(self.PRODUCTS_NAMES)
        product_names = []
        for p in products:
            product_names.append(p.text)
        return product_names

    def get_expected_items_total_price(self):
        prices = self.get_elements(self.ITEM_PRICES)
        expected_total_price = round(sum([float(p.text.strip("$")) for p in prices]), 2)
        return expected_total_price

    def get_actual_items_total_price(self):
        price = self.get_text(self.ITEM_TOTAL)
        actual_price = price.split("$")
        price = round(float(actual_price[1]), 2)
        return price

    def hit_finish(self):
        self.click(self.FINISH_BUTTON)