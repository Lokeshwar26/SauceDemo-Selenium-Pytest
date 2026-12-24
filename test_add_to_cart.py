from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 

def test_add_to_cart():
    driver=webdriver.Chrome() 
    try:
        driver.get("https://www.saucedemo.com/")
        wait=WebDriverWait(driver,10)
        username=wait.until(
            EC.visibility_of_element_located((By.ID,"user-name"))
        )
        username.send_keys("standard_user")
        password=wait.until(
            EC.visibility_of_element_located((By.ID,"password"))
        )
        password.send_keys("secret_sauce")
        login_btn=wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR,"#login-button"))
        )
        login_btn.click()
        wait.until(EC.url_contains("inventory"))
        assert "inventory" in driver.current_url
        products = driver.find_elements(By.CLASS_NAME, "inventory_item")
        print(len(products))
        product_found = False
        for prod in products:
            name = prod.find_element(By.CLASS_NAME, "inventory_item_name")
            print(name.text)
            if name.text == "Sauce Labs Backpack":
                product_found = True
                button = prod.find_element(By.CLASS_NAME, "btn_inventory")
                button.click()
                updated_button = wait.until(
                    EC.visibility_of_element_located(
                        (By.CLASS_NAME, "btn_inventory")
                    )
                )
                assert updated_button.text == "Remove"
                break
        assert product_found == True
    finally:
        driver.quit()