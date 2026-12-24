from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_js(fresh_browser):
    driver=fresh_browser
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    alert_button=driver.find_element(By.XPATH,"//button[text()='Click for JS Alert']")
    alert_button.click()
    alert=WebDriverWait(driver,10).until(EC.alert_is_present())
    assert alert.text == "I am a JS Alert"
    alert.accept()
def test_js_confirm_accept(fresh_browser):
    driver=fresh_browser
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    btn=driver.find_element(By.XPATH,"//button[text()='Click for JS Confirm']")
    btn.click()
    alert=WebDriverWait(driver,10).until(EC.alert_is_present())
    assert alert.text=="I am a JS Confirm"
    alert.accept()
    rslt=driver.find_element(By.ID,"result")
    msg=rslt.text
    assert msg =="You clicked: Ok"
def test_js_confirm_cancel(fresh_browser):
    driver=fresh_browser
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    btn=driver.find_element(By.XPATH,"//button[text()='Click for JS Confirm']")
    btn.click()
    alert=WebDriverWait(driver,10).until(EC.alert_is_present())
    assert alert.text=="I am a JS Confirm"
    alert.dismiss()
    rslt=driver.find_element(By.ID,"result")
    msg=rslt.text
    assert msg =="You clicked: Cancel"
def test_js_prompt(fresh_browser):
    driver=fresh_browser
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    btn=driver.find_element(By.XPATH,"//button[text()='Click for JS Prompt']")
    btn.click()
    alert=WebDriverWait(driver,10).until(EC.alert_is_present())
    assert alert.text=="I am a JS prompt"
    alert.send_keys("Lokesh")
    alert.accept()
    rslt=driver.find_element(By.ID,"result")
    msg=rslt.text
    assert msg =="You entered: Lokesh"