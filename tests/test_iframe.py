from selenium.webdriver.common.by import By

def test_iframe(fresh_browser):
    driver = fresh_browser
    driver.get("https://the-internet.herokuapp.com/iframe")
    driver.switch_to.frame("mce_0_ifr")
    editor = driver.find_element(By.TAG_NAME, "body")
    print("Editor text:", editor.text)
    driver.switch_to.default_content()
    heading = driver.find_element(By.TAG_NAME, "h3")
    assert heading.text == "An iFrame containing the TinyMCE WYSIWYG Editor"