
# Guru99 Bank Automation Testing Framework

## Project Overview
An automation testing framework for the Guru99 Bank application using Python, Selenium WebDriver, Pytest, and the Page Object Model (POM).

## Technologies Used
- Python
- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- OpenPyXL
- python-dotenv
- pytest-html

## Project Structure

CapstoneProject/
- pages/
  - login_page.py
  - manager_home_page.py
- tests/
  - test_guru99.py
- utilities/
  - excel_reader.py
- test_data/
  - TestData.xlsx
- .env
- .gitignore
- conftest.py
- pytest.ini
- requirements.txt
- README.md

## Test Cases

1. Verify the Guru99 login page title.
2. Verify User ID, Password, LOGIN and RESET elements.
3. Verify successful login using credentials from Excel.
4. Verify the Manager Home Page title.
5. Verify Manager and New Customer hyperlinks.

## Setup Instructions

1. Clone the repository.
2. Create a virtual environment:

   python -m venv venv

3. Activate it on Windows:

   venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Create a .env file with:

   BASE_URL=https://demo.guru99.com/V4/
   BROWSER=chrome
   LOGIN_PAGE_TITLE=Guru99 Bank Home Page
   MANAGER_PAGE_TITLE=Guru99 Bank Manager HomePage

6. Create test_data/TestData.xlsx with columns:

   UserID | Password

   Add your own generated Guru99 credentials in row 2.

## Execute Tests

Run all tests:

pytest

Generate an HTML report:

pytest --html=reports/report.html --self-contained-html

## Browser Support

The framework supports:
- Google Chrome
- Microsoft Edge

Set BROWSER in the .env file to chrome or edge.

## Security

Do not upload .env or test_data/TestData.xlsx to GitHub because they contain private configuration and login credentials.
