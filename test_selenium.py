from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("CI/CD Selenium Test")
print("Starting Chrome...")

options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(options=options)

try:
    print("Opening SauceDemo application")
    driver.get("https://www.saucedemo.com/")

    print("Checking login page")
    assert driver.find_element(By.ID, "user-name").is_displayed()
    assert driver.find_element(By.ID, "password").is_displayed()
    assert driver.find_element(By.ID, "login-button").is_displayed()
    print("Login page verified")

    print("Entering login credentials")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    print("Clicking Login")
    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    print("Verifying Products page")
    product_title = driver.find_element(By.CLASS_NAME, "title").text

    assert product_title == "Products"

    print("Products page verified")
    print("Selenium Test Result: PASS")

except Exception as e:
    print("Selenium Test Result: FAIL")
    print("Error:", e)
    raise

finally:
    driver.quit()
    print("Browser closed")