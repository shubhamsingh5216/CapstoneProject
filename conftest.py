
import pytest
import os
from dotenv import load_dotenv
from selenium import webdriver

# Load environment variables
load_dotenv()


@pytest.fixture
def driver():

    browser = os.getenv("BROWSER")

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "edge":
        driver = webdriver.Edge()

    else:
        raise ValueError("Unsupported browser. Choose chrome or edge.")

    driver.maximize_window()

    driver.get(os.getenv("BASE_URL"))

    yield driver

    driver.quit()
