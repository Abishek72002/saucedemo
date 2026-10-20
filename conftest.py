import pytest
import os
from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from pages.CartPage import CartPage
from pages.Checkout_step_one_Page import CheckoutStepOne
from pages.Checkout_step_two_Page import CheckoutStepTwo
from utilities.readProperties import ReadProperties
from pages.LoginPage import LoginPage
from utilities.readTestData import get_test_data


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="Browser to run tests on: edge or chrome. Overrides config.ini if set."
    )


def get_driver(browser):
    browser = browser.lower()
    if browser == "edge":
        options = EdgeOptions()
        options.add_argument("--inprivate")
        return webdriver.Edge(options=options)
    elif browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--incognito")
        options.add_argument("--window-size=1920,1080")
        if os.getenv("CI"):
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
        return webdriver.Chrome(options=options)
    else:
        raise ValueError(f"Unsupported browser in config.ini: {browser}")


@pytest.fixture(scope="function")
def setup(request):
    browser = request.config.getoption("--browser") or ReadProperties.get_browser()
    driver = get_driver(browser)
    driver.maximize_window()
    driver.get(ReadProperties.get_url())
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def logged_in_setup(setup):
    driver = setup
    login = LoginPage(driver)
    data = get_test_data("login_data.json")
    for entry in data:
        if entry["test_case"] == "valid_login":
            login.login(entry["username"], entry["password"])
            break
    yield driver


@pytest.fixture
def add_products_to_cart(logged_in_setup):
    driver = logged_in_setup
    cart = CartPage(driver)

    def _add(products):
        for product in products:
            cart.click_products(product)
        cart.click_cart_button()
        return cart
    return _add


@pytest.fixture
def checkout_step_two(add_products_to_cart, logged_in_setup):
    def _go(products, first="xxx", last="yyy", zip_code="7882749"):
        cart = add_products_to_cart(products)      # returns CartPage
        cart.click_checkout()
        step_one = CheckoutStepOne(logged_in_setup)  # logged_in_setup = raw driver
        step_one.enter_details(first, last, zip_code)
        step_one.click_continue()
        return CheckoutStepTwo(logged_in_setup)
    return _go


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("setup")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            screenshot_name = item.name.replace("[", "_").replace("]", "_")
            driver.save_screenshot(f"screenshots/{screenshot_name}.png")