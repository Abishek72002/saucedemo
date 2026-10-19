from selenium.webdriver.common.by import By
from base.BasePage import BasePage


class CartPage(BasePage):

    CART_PRODUCTS = (By.XPATH, "//div[@class='cart_item']")
    PRODUCTS_NAMES = (By.XPATH, "//div[@data-test='inventory-item-name']")
    CART_BUTTON = (By.ID, "shopping_cart_container")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        super().__init__(driver)

    def click_products(self, product_name):
        raw_product = f"add-to-cart-{product_name}"
        clean_product = raw_product.replace(" ","-").lower()
        product = (By.XPATH, f"//button[@data-test='{clean_product}']")
        self.click(product)

    def click_cart_button(self):
        self.click(self.CART_BUTTON)

    def get_product_count_in_cart(self):
        product_count = self.driver.find_elements(*self.CART_PRODUCTS)
        return len(product_count)

    def remove_products(self,product_name):
        raw_product = f"remove-{product_name}"
        clean_product = raw_product.replace(" ", "-").lower()
        product = (By.ID, f"{clean_product}")
        self.click(product)
    
    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def get_current_url_after(self,text):
        current_url_text = self.wait_for_url_contains(text)
        return current_url_text

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)