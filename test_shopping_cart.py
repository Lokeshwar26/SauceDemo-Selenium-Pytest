from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC 

def test_shopping_cart():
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
        login_button=wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR,"#login-button"))
        )
        login_button.click()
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
        cart_btn=wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))
        )
        cart_btn.click()
        cart_badge=wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME,"shopping_cart_badge"))
        )
        assert cart_badge.text=="1"
        product_name=wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME,"inventory_item_name"))
        )
        assert product_name.text == "Sauce Labs Backpack"
        quantity=driver.find_element(By.CLASS_NAME,"cart_quantity")
        assert quantity.text =="1"
        cart_rm=wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME,"cart_button"))
        )
        cart_rm.click()
        cart_items=driver.find_elements(By.CLASS_NAME,"cart_item")
        assert len(cart_items)==0 
    finally:
        driver.quit()