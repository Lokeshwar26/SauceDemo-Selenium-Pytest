# from selenium import webdriver
# from selenium.webdriver.common.by import By

# def test_login():

#     driver = webdriver.Chrome()

#     driver.get("https://www.saucedemo.com/")

#     driver.find_element(By.ID, "user-name").send_keys("standard_user")

#     driver.find_element(By.ID, "password").send_keys("secret_sauce")

#     driver.find_element(By.ID, "login-button").click()

#     assert "inventory" in driver.current_url

#     driver.quit()
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.by import By 

# def test_login():
#     driver=webdriver.Chrome()
#     driver.get("https://www.saucedemo.com/")
#     wait=WebDriverWait(driver,10)

#     username = wait.until(
#         EC.visibility_of_element_located((By.ID, "user-name"))
#     )
#     username.send_keys("standard_user")

#     password = wait.until(
#         EC.visibility_of_element_located((By.ID, "password"))
#     )
#     password.send_keys("secret_sauce")

#     login_button = wait.until(
#         EC.element_to_be_clickable((By.ID, "login-button"))
#     )
#     login_button.click()

#     wait.until(EC.url_contains("inventory"))
#     assert "inventory" in driver.current_url
#     driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login():
    driver=webdriver.Chrome()
    try:
            driver.get("https://www.saucedemo.com/")
            wait=WebDriverWait(driver,10)
            username=wait.until(
                 EC.visibility_of_element_located((By.ID,"user-name"))
            )
            username.send_keys("standard_user")
            password=wait.until(
                 EC.visibility_of_element_located((By.NAME,"password"))
            )
            password.send_keys("wrong123")
            login=wait.until(
                 EC.element_to_be_clickable((By.CSS_SELECTOR,"#login-button"))
            )
            login.click()
            error = wait.until(
                  EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")
            )
            )
            assert "do not match" in error.text
            assert "inventory" not in driver.current_url 
    finally:
         driver.quit()