from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
class InventoryPage:
    def __init__(self,driver):
        self.driver=driver 
    product_name=(By.CLASS_NAME,"inventory_item_name")
    add_cart_btn=(By.CLASS_NAME,"btn_inventory")

    def click_add_to_cart(self):
        self.driver.find_element(*self.add_cart_btn).click()
    def add_product_to_cart(self, product_name):
        wait=WebDriverWait(self.driver,10)
        products = wait.until(
            EC.presence_of_all_elements_located(
                (By.CLASS_NAME,"inventory_item")
            )
        )

        for prod in products:
            name = prod.find_element(
                By.CLASS_NAME, "inventory_item_name"
            )

            if name.text == product_name:
                button = prod.find_element(
                    By.CLASS_NAME, "btn_inventory"
                )

                button.click()

                return True

        return False
    def sort_products_low_to_high(self):
        wait=WebDriverWait(self.driver,10)
        sort_dropdown=wait.until(
             EC.visibility_of_element_located(
             (By.CLASS_NAME,"product_sort_container")
             ))
        sort=Select(sort_dropdown)
        sort.select_by_value("lohi")
    def sort_products_high_to_low(self):
        wait=WebDriverWait(self.driver,10)
        sort_dropdown=wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME,"product_sort_container")
            )
        )
        sort=Select(sort_dropdown)
        sort.select_by_visible_text("Price (high to low)")
    def sort_products_name_z_to_a(self):
        wait=WebDriverWait(self.driver,10)
        sort_dropdown=wait.until(
                    EC.visibility_of_element_located(
                        (By.CLASS_NAME,"product_sort_container")
                    )
                )
        sort=Select(sort_dropdown)
        sort.select_by_index(1)
    def get_product_names(self):
        wait=WebDriverWait(self.driver,10)
        names=wait.until(
            EC.visibility_of_all_elements_located(
                (By.CLASS_NAME,"inventory_item_name")
            )
        )
        prod_names=[]
        for prods in names:
            prod_names.append(prods.text)
        return prod_names
    def get_selected_sort_option(self):
            sort_dropdown=self.driver.find_element(By.CLASS_NAME,"product_sort_container")
            sort=Select(sort_dropdown)
            sort.select_by_value("lohi")
            return sort.first_selected_option.text
    def get_product_prices(self):
         prices=self.driver.find_elements(By.CLASS_NAME,"inventory_item_price")
         list_of_prices=[]
         for price in prices:
              price_text=price.text
              price_value=float(price_text.replace("$",""))
              list_of_prices.append(price_value)
         return list_of_prices
    def get_product_cards(self, product_name):
        wait=WebDriverWait(self.driver,10)
        prods = wait.until(
            EC.presence_of_all_elements_located(
                (By.CLASS_NAME,"inventory_item")
            )
        )
        for prod in prods:
            prod_name = prod.find_element(By.CLASS_NAME, "inventory_item_name")
            if prod_name.text == product_name:
                return True

        return False