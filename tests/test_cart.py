import pytest
from pages.CartPage import CartPage


class TestCart:

    # @pytest.mark.smoke
    # @pytest.mark.regression
    # @pytest.mark.cart
    # def test_addition_and_removal_in_cart(self, logged_in_setup):
    #     driver = logged_in_setup
    #     self.cart = CartPage(driver)
    #     cart_products = ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie"]
    #     for product in cart_products:
    #         self.cart.click_products(product)
    #     self.cart.click_cart_button()
    #     assert self.cart.get_product_count_in_cart() == len(cart_products)
    #     for index, r in enumerate(cart_products):
    #         self.cart.remove_products(r)
    #         expected_count = len(cart_products) - (index + 1)
    #         assert self.cart.get_product_count_in_cart() == expected_count
    #     self.cart.click_continue_shopping()
    #     actual_url = self.cart.wait_for_url_contains("inventory.html")
    #     assert "inventory.html" in actual_url

    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.cart
    def test_addition_and_removal_in_cart(self, add_products_to_cart):
        products = ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie"]
        self.cart = add_products_to_cart(products)
        assert self.cart.get_product_count_in_cart() == len(products)
        for index, r in enumerate(products):
            self.cart.remove_products(r)
            expected_count = len(products) - (index + 1)
            assert self.cart.get_product_count_in_cart() == expected_count
        self.cart.click_continue_shopping()
        actual_url = self.cart.wait_for_url_contains("inventory.html")
        assert "inventory.html" in actual_url