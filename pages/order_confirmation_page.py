from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OrderConfirmationPage:
    def __init__(self,driver):
        self.driver=driver
    confirm_head=(By.CLASS_NAME,"complete-header")
    confirm_message=(By.CLASS_NAME,"complete-text")

    def get_confirmation_heading(self):
        wait = WebDriverWait(self.driver, 10)
        heading = wait.until(
        EC.visibility_of_element_located(self.confirm_head)
    )
        return heading.text
    def get_confirmation_message(self):
        message=self.driver.find_element(*self.confirm_message)
        return message.text