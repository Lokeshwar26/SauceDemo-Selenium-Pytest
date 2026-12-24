from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_checkout_end_to_end():
    driver=webdriver.Chrome()

    try:
        wait=WebDriverWait(driver,10)
        driver.get("https://www.saucedemo.com/")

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
        products=driver.find_elements(By.CLASS_NAME,"inventory_item")
        print(len(products))
        product_found=False
        for prod in products:
            name=prod.find_element(By.CLASS_NAME,"inventory_item_name")
            if name.text=="Sauce Labs Bike Light":
                product_found=True
                btn=prod.find_element(By.CLASS_NAME,"btn_inventory")
                btn.click()
                updated_btn=prod.find_element(By.CLASS_NAME,"btn_inventory")
                assert updated_btn.text=="Remove"
                break 
        assert product_found==True
        cart=wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))
        )
        cart.click()
        cart_badge=driver.find_element(By.CLASS_NAME,"shopping_cart_badge")
        assert cart_badge.text=="1"
        product_name=wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME,"inventory_item_name"))
        )
        assert product_name.text =="Sauce Labs Bike Light"
        checkout_btn=driver.find_element(By.CLASS_NAME,"checkout_button")
        checkout_btn.click()
        first_name=wait.until(
            EC.visibility_of_element_located((By.ID,"first-name"))   
        )
        first_name.send_keys("Lokesh")
        last_name=wait.until(
                    EC.visibility_of_element_located((By.ID,"last-name"))   
                )
        last_name.send_keys("Reddy")
        zip_add=wait.until(
            EC.visibility_of_element_located((By.ID,"postal-code"))
        )
        zip_add.send_keys("560064")
        continue_btn=wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME,"btn_action"))
        )
        continue_btn.click()
        page_conf=driver.find_element(By.CLASS_NAME,"title")
        assert page_conf.text=="Checkout: Overview"
        overview_product=wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME,"inventory_item_name"))
        )
        assert overview_product.text =="Sauce Labs Bike Light" 
        price=driver.find_element(By.CLASS_NAME,"inventory_item_price")
        assert price.text =="$9.99"
        finish_btn=driver.find_element(By.CLASS_NAME,"cart_button")
        finish_btn.click()
        complete_chck=driver.find_element(By.CLASS_NAME,"complete-header")
        assert complete_chck.text=="Thank you for your order!"
    finally:
        driver.quit()
