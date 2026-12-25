from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class CheckOutPage:
    def __init__(self,driver):
        self.driver=driver
    checkout_btn=(By.CLASS_NAME,"checkout_button")
    first_name=(By.ID,"first-name")
    last_name=(By.ID,"last-name")
    postal_code=(By.ID,"postal-code")
    continue_btn=(By.CLASS_NAME,"btn_action")
    item_price = (By.CLASS_NAME, "inventory_item_price")
    finish_btn = (By.ID, "finish")
    def click_checkout(self):
        self.driver.find_element(*self.checkout_btn).click()
        print("Current URL:", self.driver.current_url)
        print("Current title:", self.driver.title)
    def enter_firstname(self,first_name):
        self.driver.find_element(*self.first_name).send_keys(first_name)
    def enter_lastname(self,last_name):
        self.driver.find_element(*self.last_name).send_keys(last_name)
    def enter_postalcode(self,postal_code):
        self.driver.find_element(*self.postal_code).send_keys(postal_code)
    def click_continue(self):
        self.driver.find_element(*self.continue_btn).click()
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.url_contains("checkout-step-two.html")
        )
    def get_item_price(self):
        wait = WebDriverWait(self.driver, 10)

        price = wait.until(
            EC.visibility_of_element_located(self.item_price)
        )

        return price.text
    def click_finish(self):
        self.driver.find_element(*self.finish_btn).click()