from selenium import webdriver
def test_open_website():
    driver = webdriver.Chrome()
    driver.get("https://example.com")
    assert driver.title == "Example Domain"
    driver.quit()