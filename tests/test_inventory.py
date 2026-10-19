import pytest
from pages.InventoryPage import InventoryPage


class TestInventory:

    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.cart
    def test_add_single_item_to_cart(self,logged_in_setup):
        self.driver = logged_in_setup
        self.cart = InventoryPage(self.driver)
        self.cart.add_product_to_cart("Sauce Labs Backpack")
        actual_cart_count=self.cart.get_cart_count()
        expected_cart_count = 1
        assert actual_cart_count == expected_cart_count, f"Expected:{expected_cart_count}, Actual:{actual_cart_count}"

    @pytest.mark.regression
    @pytest.mark.sorting
    @pytest.mark.parametrize("sort_value, reverse, sort_type", [
        ("lohi", False, "price"),
        ("hilo", True, "price"),
        ("az", False, "name"),
        ("za", True, "name")
    ])
    def test_sorting(self,logged_in_setup, sort_value, reverse, sort_type):
        self.driver = logged_in_setup
        self.sort = InventoryPage(self.driver)
        self.sort.sort_products(sort_value)

        if sort_type == "price":
            actual = self.sort.get_price()

        else:
            actual = self.sort.get_product_name()

        assert actual == sorted(actual, reverse=reverse), f"Not sorted well{actual}"