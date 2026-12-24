import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_cart(login):
    assert "inventory" in login.current_url
@pytest.mark.smoke
def test_title(fresh_browser):
    assert "Swag Labs" in fresh_browser.title
@pytest.mark.regression
def test_url(fresh_browser):
     assert "saucedemo.com" in fresh_browser.current_url
@pytest.mark.parametrize(
        "username,password",
        [
            ("lokesh","pass123"),
            ("admin","admin123"),
            ("tester","test123")
        ]
)
def test_login(fresh_browser,username,password):
    wait=WebDriverWait(fresh_browser,10)
    username_field=fresh_browser.find_element(By.ID,"user-name")
    username_field.send_keys(username)
    password_field=fresh_browser.find_element(By.ID,"password")
    password_field.send_keys(password)
    login_btn=fresh_browser.find_element(By.CSS_SELECTOR,"#login-button")
    login_btn.click()
    error = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
        )
    assert "do not match" in error.text
    assert "inventory" not in fresh_browser.current_url
    print(username,password)