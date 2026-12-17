
import os

from dotenv import load_dotenv
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.manager_home_page import ManagerHomePage
from utilities.excel_reader import ExcelReader


# Load environment variables
load_dotenv()


def login_to_manager_home(driver):
    """Reusable login operation."""

    credentials = ExcelReader.get_login_credentials()

    user_id = credentials[0]
    password = credentials[1]

    login_page = LoginPage(driver)

    login_page.enter_user_id(user_id)
    login_page.enter_password(password)
    login_page.click_login()

    # Wait until Manager Home Page loads
    WebDriverWait(driver, 10).until(
        EC.title_is(os.getenv("MANAGER_PAGE_TITLE"))
    )

    assert "Managerhomepage.php" in driver.current_url, \
    "Login did not navigate to Manager Home Page"


# TC1: Verify login page title
def test_login_page_title(driver):

    expected_title = os.getenv("LOGIN_PAGE_TITLE")
    actual_title = driver.title

    print("\n========== TC1: Login Page Title ==========")
    print("Expected Title:", expected_title)
    print("Actual Title  :", actual_title)

    assert actual_title == expected_title

    print("Result: PASSED")


# TC2: Verify login page elements
def test_login_page_elements(driver):

    login_page = LoginPage(driver)

    print("\n========== TC2: Login Page Elements ==========")

    user_id = login_page.is_element_displayed(login_page.USER_ID)
    password = login_page.is_element_displayed(login_page.PASSWORD)
    login = login_page.is_element_displayed(login_page.LOGIN_BUTTON)
    reset = login_page.is_element_displayed(login_page.RESET_BUTTON)

    print("User ID Field :", "Displayed" if user_id else "Not Displayed")
    print("Password Field:", "Displayed" if password else "Not Displayed")
    print("LOGIN Button  :", "Displayed" if login else "Not Displayed")
    print("RESET Button  :", "Displayed" if reset else "Not Displayed")

    assert user_id and password and login and reset

    print("Result: PASSED")


# TC3: Verify successful login using Excel credentials
def test_successful_login(driver):

    print("\n========== TC3: Successful Login ==========")

    login_to_manager_home(driver)

    expected_title = os.getenv("MANAGER_PAGE_TITLE")
    actual_title = driver.title

    print("Login using Excel Credentials: Successful")
    print("Expected Title:", expected_title)
    print("Actual Title  :", actual_title)
    print("Current URL   :", driver.current_url)

    assert actual_title == expected_title

    print("Result: PASSED")


# TC4: Verify Manager Home Page title
def test_manager_home_page_title(driver):

    print("\n========== TC4: Manager Home Page Title ==========")

    login_to_manager_home(driver)

    expected_title = os.getenv("MANAGER_PAGE_TITLE")
    actual_title = driver.title

    print("Expected Title:", expected_title)
    print("Actual Title  :", actual_title)

    assert actual_title == expected_title

    print("Result: PASSED")


# TC5: Verify Manager Home Page hyperlinks
def test_manager_home_page_links(driver):

    print("\n========== TC5: Manager Home Page Links ==========")

    login_to_manager_home(driver)

    manager_page = ManagerHomePage(driver)

    manager_link = manager_page.is_element_displayed(
        manager_page.MANAGER_LINK
    )

    new_customer_link = manager_page.is_element_displayed(
        manager_page.NEW_CUSTOMER_LINK
    )

    print("Manager Hyperlink      :", "Displayed" if manager_link else "Not Displayed")
    print("New Customer Hyperlink :", "Displayed" if new_customer_link else "Not Displayed")

    assert manager_link, "Manager hyperlink is missing"
    assert new_customer_link, "New Customer hyperlink is missing"

    print("Result: PASSED")