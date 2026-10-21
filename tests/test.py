import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.edge.options import Options

edge_options = Options()
edge_options.add_argument("--inprivate")
driver = webdriver.Edge(options=edge_options)
wait = WebDriverWait(driver,15)

driver.maximize_window()
driver.get("https://www.saucedemo.com")

wait.until(ec.presence_of_element_located((By.CSS_SELECTOR, "#user-name"))).send_keys("standard_user")
wait.until(ec.presence_of_element_located((By.CSS_SELECTOR, "#password"))).send_keys("secret_sauce")
wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "#login-button"))).click()

products_in_inventory = wait.until(ec.visibility_of_all_elements_located((By.XPATH,"//div[@class='inventory_item_name ']")))

inventory_products = []
for p in products_in_inventory:
    inventory_products.append(p.text)

products = wait.until(ec.visibility_of_all_elements_located((By.XPATH, "//button[@class='btn btn_primary btn_small btn_inventory ']")))

for p in products:
    # product = p.text
    # if "Light" in product:
        p.click()
    #     break
    # print(p.text)

wait.until(ec.element_to_be_clickable((By.ID,"shopping_cart_container"))).click()
wait.until(ec.element_to_be_clickable((By.ID,"checkout"))).click()
wait.until(ec.element_to_be_clickable((By.ID,"first-name"))).send_keys("abcdef")
wait.until(ec.element_to_be_clickable((By.ID,"last-name"))).send_keys("mnopqrs")
wait.until(ec.element_to_be_clickable((By.ID,"postal-code"))).send_keys("122348")
wait.until(ec.element_to_be_clickable((By.ID,"continue"))).click()

products_in_cart = wait.until(ec.presence_of_all_elements_located((By.XPATH,"//div[@class='inventory_item_name']")))
cart_products = []
for p in products_in_cart:
    cart_products.append(p.text)
print(inventory_products)
print(cart_products)

assert inventory_products == cart_products

prices = wait.until(ec.visibility_of_all_elements_located((By.XPATH,"//div[@class='inventory_item_price']")))
expected_total = round(sum([float(p.text.strip("$")) for p in prices]), 2)

actual_total = wait.until(ec.visibility_of_element_located((By.XPATH, "//div[@class='summary_subtotal_label']")))
a_total = actual_total.text.split("$")
total = round(float(a_total[1]), 2)
wait.until(ec.element_to_be_clickable((By.ID, "finish"))).click()
print(wait.until(ec.presence_of_element_located((By.XPATH, "//h2[@class='complete-header']"))).text)
time.sleep(2)