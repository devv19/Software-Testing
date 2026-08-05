from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Open Website
driver.get("https://www.saucedemo.com/")

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# Add Products
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()

# Open Cart
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Read Product Prices
prices = driver.find_elements(By.CLASS_NAME, "inventory_item_price")

total = 0

for price in prices:
    total += float(price.text.replace("$", ""))

# Checkout
driver.find_element(By.ID, "checkout").click()

driver.find_element(By.ID, "first-name").send_keys("John")
driver.find_element(By.ID, "last-name").send_keys("Doe")
driver.find_element(By.ID, "postal-code").send_keys("560001")

driver.find_element(By.ID, "continue").click()

# Read Billing Details
subtotal = float(driver.find_element(By.CLASS_NAME,
    "summary_subtotal_label").text.split("$")[1])

tax = float(driver.find_element(By.CLASS_NAME,
    "summary_tax_label").text.split("$")[1])

final_amount = float(driver.find_element(By.CLASS_NAME,
    "summary_total_label").text.split("$")[1])

discount = 0
shipping = 0

calculated_amount = subtotal + tax

# Verification
if abs(calculated_amount - final_amount) < 0.01:
    status = "PASS"
else:
    status = "FAIL"
    driver.save_screenshot("billing_error.png")

# Generate Report
with open("billing_report.txt", "w") as report:
    report.write("===== BILL REPORT =====\n")
    report.write(f"Total Price : ${subtotal}\n")
    report.write(f"Discount    : ${discount}\n")
    report.write(f"GST         : ${tax}\n")
    report.write(f"Shipping    : ${shipping}\n")
    report.write(f"Final Amount: ${final_amount}\n")
    report.write(f"Test Status : {status}\n")

print("Report Generated Successfully")

driver.quit()