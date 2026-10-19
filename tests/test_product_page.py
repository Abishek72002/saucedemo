import pytest
from pages.InventoryPage import InventoryPage
from pages.ProductPage import ProductPage


class TestProductPage:

    @pytest.mark.smoke
    @pytest.mark.ProductPage
    @pytest.mark.regression
    @pytest.mark.parametrize("product_name",[
        ("Sauce Labs Backpack"),
        ("Sauce Labs Bike Light"),
        ("Sauce Labs Bolt T-Shirt"),
        ("Sauce Labs Fleece Jacket"),
        ("Sauce Labs Onesie"),
        ("Test.allTheThings() T-Shirt (Red)")
    ])
    def test_product_page(self,logged_in_setup, product_name):
        self.driver = logged_in_setup
        self.product = ProductPage(self.driver)
        inventory_page = InventoryPage(self.driver)
        inventory_page.click_product(product_name)
        actual_product_name = self.product.get_product_name()
        actual_product_description = self.product.get_product_description()
        self.product.click_add_to_cart()
        assert actual_product_name == product_name
        assert actual_product_description != ""
        assert inventory_page.get_cart_count() == 1
        self.product.click_back_to_products()
        assert "inventory.html" in self.product.wait_for_url_contains("inventory.html")