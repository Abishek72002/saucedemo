import pytest
from pages.Checkout_step_one_Page import CheckoutStepOne


class TestCheckout:

    @pytest.mark.checkout
    @pytest.mark.regression
    @pytest.mark.smoke
    def test_navigate_to_checkout(self, add_products_to_cart, logged_in_setup):
        products = ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie"]
        self.cart = add_products_to_cart(products)
        self.checkout = CheckoutStepOne(logged_in_setup)
        self.cart.click_checkout()
        actual_url = self.cart.wait_for_url_contains("checkout-step-one.html")
        assert "checkout-step-one.html" in actual_url
        self.checkout.enter_details("xxx", "yyy", "7882749")
        self.checkout.click_continue()
        assert self.checkout.wait_for_url_contains("checkout-step-two")

    @pytest.mark.checkout2
    @pytest.mark.regression
    @pytest.mark.smoke
    def test_checkout_page_two(self, checkout_step_two):
        products = ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie"]
        step_two = checkout_step_two(products)
        assert step_two.get_products_in_cart() == products
        assert step_two.get_expected_items_total_price() == step_two.get_actual_items_total_price()
        step_two.hit_finish()
        assert step_two.wait_for_url_contains("checkout-complete.html")