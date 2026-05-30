from pytest_bdd import scenarios, given, when, then

from utils.driver_factory import DriverFactory
from test.pages.login_page import LoginPage
from test.pages.inventory_page import InventoryPage


scenarios("../features/login.feature")


@given("user opens SauceDemo website")
def open_application():

    global driver
    global login_page

    driver = DriverFactory.get_driver()

    login_page = LoginPage(driver)
    login_page.open_url()


@when("user enters valid username and password")
def valid_login():

    login_page.login(
        username="standard_user",
        password="secret_sauce"
    )


@then("user should login successfully")
def verify_login():

    assert "inventory" in driver.current_url

    inventory_page = InventoryPage(driver)

    inventory_page.add_product_to_cart()

    assert inventory_page.get_cart_count() == "1"

    inventory_page.logout()

    driver.quit()


@when("user enters invalid username and password")
def invalid_login():

    login_page.login(
        username="wrong_user",
        password="wrong_password"
    )


@then("error message should be displayed")
def verify_error_message():

    assert "Epic sadface" in login_page.get_error_message()

    driver.quit()