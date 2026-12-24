from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_window(fresh_browser):
    driver=fresh_browser
    driver.get("https://the-internet.herokuapp.com/windows")
    parent_window=driver.current_window_handle
    link=driver.find_element(By.XPATH,"//a[text()='Click Here']")
    link.click()
    all_windows=driver.window_handles
    driver.switch_to.window(all_windows[1])
    heading=driver.find_element(By.TAG_NAME,"h3")
    head_text=heading.text
    assert head_text=="New Window"
    driver.close()
    driver.switch_to.window(parent_window)