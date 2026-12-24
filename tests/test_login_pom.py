from pages.login_page import LoginPage 
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckOutPage
from pages.order_confirmation_page import OrderConfirmationPage
def test_login_pom(fresh_browser):
    login_page=LoginPage(fresh_browser)
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()
    assert login_page.is_login_successful()
def test_add_to_cart(fresh_browser):
     login_page=LoginPage(fresh_browser)
     login_page.enter_username("standard_user")
     login_page.enter_password("secret_sauce")
     login_page.click_login()
     inventory_page=InventoryPage(fresh_browser)
     result=inventory_page.add_product_to_cart("Sauce Labs Backpack")
     assert result
def test_remove_product_from_cart(fresh_browser):
     login_page=LoginPage(fresh_browser)
     login_page.enter_username("standard_user")
     login_page.enter_password("secret_sauce")
     login_page.click_login()
     inventory_page=InventoryPage(fresh_browser)
     result=inventory_page.add_product_to_cart("Sauce Labs Backpack")
     assert result
     cart_page=CartPage(fresh_browser)
     cart_page.open_cart()
     assert cart_page.check_product_name("Sauce Labs Backpack")
     cart_page.remove_product()
     assert cart_page.empty_cart()
def test_sort_products_low_to_high(fresh_browser):
     login_page=LoginPage(fresh_browser)
     login_page.enter_username("standard_user")
     login_page.enter_password("secret_sauce")
     login_page.click_login()
     inventory_page=InventoryPage(fresh_browser)
     inventory_page.sort_products_low_to_high()
     actual_prices=inventory_page.get_product_prices()
     expeted_prices=sorted(actual_prices)
     assert actual_prices==expeted_prices
     selected_option=inventory_page.get_selected_sort_option()
     assert selected_option=="Price (low to high)"
def test_sorting_high_to_low(fresh_browser):
     login_page=LoginPage(fresh_browser)
     login_page.enter_username("standard_user")
     login_page.enter_password("secret_sauce")
     login_page.click_login()
     inventory_page=InventoryPage(fresh_browser)
     inventory_page.sort_products_high_to_low()
     actual_prices=inventory_page.get_product_prices()
     expected_prices=sorted(actual_prices,reverse=True)
     assert actual_prices == expected_prices
def test_sorting_z_to_a(fresh_browser):
     login_page=LoginPage(fresh_browser)
     login_page.enter_username("standard_user")
     login_page.enter_password("secret_sauce")
     login_page.click_login()
     inventory_page=InventoryPage(fresh_browser)
     inventory_page.sort_products_name_z_to_a()
     actual_names=inventory_page.get_product_names()
     expected_names=sorted(actual_names,reverse=True)
     assert actual_names==expected_names
def test_complete_checkout(fresh_browser):
     login_page=LoginPage(fresh_browser)
     login_page.enter_username("standard_user")
     login_page.enter_password("secret_sauce")
     login_page.click_login()
     inventory_page=InventoryPage(fresh_browser)
     result=inventory_page.add_product_to_cart("Sauce Labs Backpack")
     assert result
     cart_page=CartPage(fresh_browser)
     cart_page.open_cart()
     assert cart_page.check_product_name("Sauce Labs Backpack")
     checkout_page=CheckOutPage(fresh_browser)
     checkout_page.click_checkout()
     checkout_page.enter_firstname("Lokesh")
     checkout_page.enter_lastname("reddy")
     checkout_page.enter_postalcode('560064')
     checkout_page.click_continue()
     actual_price=checkout_page.get_item_price()
     assert actual_price=="$29.99"
     checkout_page.click_finish()
     confirmation_page=OrderConfirmationPage(fresh_browser)
     actual_heading=confirmation_page.get_confirmation_heading()
     assert actual_heading=="Thank you for your order!"
def test_check_products(fresh_browser):
     login_page=LoginPage(fresh_browser)
     login_page.enter_username("standard_user")
     login_page.enter_password("secret_sauce")
     login_page.click_login()
     inventory_page=InventoryPage(fresh_browser)
     assert inventory_page.get_product_cards("Sauce Labs Backpack")
     assert not inventory_page.get_product_cards("Unknown products")