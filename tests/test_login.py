"""from selenium.webdriver.common.by import By

# ✅ Positive Test 1
def test_login_valid_user(driver):
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert "inventory" in driver.current_url

# ✅ Positive Test 2 (another valid user)
def test_login_performance_user(driver):
    driver.find_element(By.ID, "user-name").send_keys("performance_glitch_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert "inventory" in driver.current_url


# ❌ Negative Test 1 (locked user)
def test_login_locked_user(driver):
    driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    assert "locked out" in error.text.lower()


# ❌ Negative Test 2 (wrong password)
def test_login_wrong_password(driver):
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()

    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    assert "username and password do not match" in error.text.lower()

# this above code is for simple test cases execution without POM using. That's why i used 4 test cases with proper
functionality in one file like locators, fields, actions etc."""


"""
#This below script is executed with page object model (POM) method using. That's why here only using data set not
locators, actions, etc. 

from pages.login_page import LoginPage

def test_login_valid_user(driver):
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url


def test_login_performance_user(driver):
    login = LoginPage(driver)
    login.login("performance_glitch_user", "secret_sauce")

    assert "inventory" in driver.current_url

def test_login_locked_user(driver):
    login = LoginPage(driver)
    login.login("locked_out_user", "secret_sauce")

    assert "locked out" in login.get_error_message().lower()


def test_login_invalid_password(driver):
    login = LoginPage(driver)
    login.login("standard_user", "wrong_password")

    assert "do not match" in login.get_error_message().lower()"""

# Now I will be using in my below script parametrize functionality means data-driven testing. I will write one
# test that runs with multiple data sets without using CSV or Excel file. I will execute in my script right now keep
#using POM.
import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("username,password,expected", [
    ("standard_user", "secret_sauce", "success"),
    ("performance_glitch_user", "secret_sauce", "success"),
    ("locked_out_user", "secret_sauce", "locked"),
    ("standard_user", "wrong_password", "invalid"),
    ("wrong_user", "wrong_password", "invalid"),
    ("wrong_user", "secret_sauce", "invalid"),
])
def test_login_data_driven(driver, username, password, expected):
    login = LoginPage(driver)
    login.login(username, password)

    if expected == "success":
        '''assert "inventory" in driver.current_url'''
        assert "wrong_text" in driver.current_url

    elif expected == "locked":
        assert "locked out" in login.get_error_message().lower()

    elif expected == "invalid":
        assert "do not match" in login.get_error_message().lower()
