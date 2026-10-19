from selenium.webdriver.support.select import Select
from base.BasePage import BasePage
from selenium.webdriver.common.by import By


class InventoryPage(BasePage):
    CART_COUNT = (By.XPATH, "//span[@class='shopping_cart_badge']")
    DROP_DOWN = (By.XPATH, "//select[@class='product_sort_container']")
    PRICES = (By.XPATH, "//div[@data-test='inventory-item-price']")
    PRODUCTS_NAMES = (By.XPATH, "//div[@data-test='inventory-item-name']")

    def __init__(self, driver):
        super().__init__(driver)

    def add_product_to_cart(self, product_name):
        raw_product = f"add-to-cart-{product_name}"
        clean_product = raw_product.replace(" ","-").lower()
        product = (By.XPATH, f"//button[@data-test='{clean_product}']")
        self.click(product)

    def get_cart_count(self):
        cart_count = self.get_text(self.CART_COUNT)
        return int(cart_count)

    def sort_products(self,value):
        drop_down = self.get_element(self.DROP_DOWN)
        select = Select(drop_down)
        select.select_by_value(value)

    def get_price(self):
        price_list=[]
        prices = self.get_elements(self.PRICES)
        for price in prices:
            price_list.append(price.text)
        float_list = [float(price.replace("$", "")) for price in price_list]
        return float_list

    def get_product_name(self):
        product_name_list=[]
        products = self.get_elements(self.PRODUCTS_NAMES)
        for product in products:
            product_name_list.append(product.text)
        return product_name_list

    def click_product(self, product_name):
        products = self.get_elements(self.PRODUCTS_NAMES)
        for product in products:
            product_text = product.text
            if product_name == product_text:
                product.click()
                break