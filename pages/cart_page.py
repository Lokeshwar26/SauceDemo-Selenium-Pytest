from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class CartPage:
    def  __init__(self,driver):
        self.driver=driver
    cart_icon=(By.CLASS_NAME,"shopping_cart_link")
    product_name=(By.CLASS_NAME,"inventory_item_name")
    remove_button=(By.CLASS_NAME,"cart_button")

    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()
    def check_product_name(self,product_name):
        wait=WebDriverWait(self.driver,10)
        products=wait.until(
            EC.visibility_of_all_elements_located(
                self.product_name
            )
        )
        for product in products:
            if product.text==product_name:
                return True
        return False
    def remove_product(self):
        self.driver.find_element(*self.remove_button).click()
    def empty_cart(self):
        cart_items=self.driver.find_elements(By.CLASS_NAME,"cart_item")
        total=len(cart_items)
        if total==0:
            return True
        return False 