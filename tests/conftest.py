import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture(scope="function", autouse=True)
def setup():
    print("AUTOUSE FIXTURE EXECUTED")

@pytest.fixture(scope="function")
def fresh_browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()
@pytest.fixture
def login(fresh_browser):
    driver=fresh_browser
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
    yield driver
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        print(item.name, report.outcome)

        if report.failed:
            print(report.longrepr)

            driver = item.funcargs.get("fresh_browser")

            if driver:
                driver.save_screenshot(f"{item.name}.png")
                print("Screenshot captured!")
    print("Screenshot captured!")
def pytest_sessionstart(session):
    print("TESTING SESSION STARTED")
def pytest_sessionfinish(session, exitstatus):
    print("TESTING SESSION FINISHED")
def pytest_runtest_setup(item):
    print("BEFORE TEST:", item.name)
def pytest_runtest_teardown(item):
    print("AFTER TEST:", item.name)