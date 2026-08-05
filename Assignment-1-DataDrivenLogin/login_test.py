from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

driver = webdriver.Chrome()

data = pd.read_csv("users.csv")

results = []

for index, row in data.iterrows():

    driver.get("https://www.saucedemo.com/")

    time.sleep(1)

    driver.find_element(By.ID, "user-name").clear()
    driver.find_element(By.ID, "user-name").send_keys(row["username"])

    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(row["password"])

    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    if "inventory" in driver.current_url:
        status = "PASS"
        driver.back()
    else:
        status = "FAIL"

    results.append({
        "Username": row["username"],
        "Password": row["password"],
        "Result": status
    })

output = pd.DataFrame(results)
output.to_csv("login_results.csv", index=False)

driver.quit()

print("Testing Completed")