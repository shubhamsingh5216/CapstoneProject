# Guru99 Bank Automation Testing Framework

Automated UI tests for the Guru99 Bank demo application, built with Python, Selenium WebDriver, Pytest, and the Page Object Model (POM). The suite checks the login page, signs in with credentials supplied from an Excel workbook, and verifies the manager page.

> **Note:** These tests use the public Guru99 demo site. The site, its test accounts, and its availability are managed externally and may change. Use credentials that are valid for the demo environment; do not use personal or production credentials.

## Contents

- [Features](#features)
- [Technology stack](#technology-stack)
- [Project structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation and configuration](#installation-and-configuration)
- [Running the tests](#running-the-tests)
- [Test cases and screenshots](#test-cases-and-screenshots)
- [HTML reports](#html-reports)
- [Troubleshooting](#troubleshooting)
- [Security](#security)

## Features

- Browser UI automation using Selenium WebDriver.
- Pytest fixtures for browser setup and teardown.
- Page Object Model classes for the login and manager pages.
- Login credentials read from `test_data/TestData.xlsx` rather than embedded in test code.
- Browser and expected page titles configured through a local `.env` file.
- Optional self-contained HTML test reports.
- Per-test screenshot slots below, ready for screenshots to be added to the repository.

## Technology stack

- Python 3.10 or later (recommended; the pinned Pytest version requires a recent Python release).
- Selenium WebDriver 4.
- Pytest and pytest-html.
- OpenPyXL for reading Excel test data.
- python-dotenv for local configuration.
- Google Chrome or Microsoft Edge.

Selenium 4 includes Selenium Manager, which can resolve a compatible browser driver automatically in typical setups. The selected browser must still be installed, and first-time driver setup may require an internet connection.

## Project structure

```text
CapstoneProject/
├── pages/
│   ├── login_page.py
│   └── manager_home_page.py
├── reports/                    # Local generated reports (ignored by Git)
├── test_data/
│   └── TestData.xlsx            # Create locally; do not commit
├── tests/
│   └── test_guru99.py
├── utilities/
│   └── excel_reader.py
├── screenshots/                 # Add test evidence here (create this folder)
├── .env                         # Create locally; do not commit
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Prerequisites

1. Install Python 3.10 or later and ensure `python` and `pip` are available in your terminal. On Windows, the Python installer option to add Python to `PATH` is useful.
2. Install either Google Chrome or Microsoft Edge.
3. Clone the GitHub repository and open its project folder in VS Code or a terminal.
4. Have valid Guru99 demo login credentials available for the login tests (TC3–TC5).

## Installation and configuration

The commands below are for Windows PowerShell. Run them from the project root (the folder containing `requirements.txt`).

### 1. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation due to its execution policy, activate the environment from Command Prompt instead with `.venv\Scripts\activate.bat`, or use the appropriate policy permitted by your machine administrator.

### 2. Install the project dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The dependency versions are pinned in `requirements.txt` for repeatable installs. If installation fails, confirm that the virtual environment is active and that the Python version meets the prerequisites.

### 3. Create the local environment file

Create a file named `.env` in the project root and add the following settings:

```dotenv
BASE_URL=https://demo.guru99.com/V4/
BROWSER=chrome
LOGIN_PAGE_TITLE=Guru99 Bank Home Page
MANAGER_PAGE_TITLE=Guru99 Bank Manager HomePage
```

For Microsoft Edge, change `BROWSER=chrome` to `BROWSER=edge`. The value must be lowercase. Keep the two page-title values as shown unless the application changes its titles.

### 4. Prepare the Excel login data

Create `test_data/TestData.xlsx` locally. In the first worksheet, put the credential headers in row 1 and the demo credentials in row 2:

| Cell | Value |
| --- | --- |
| A1 | UserID |
| B1 | Password |
| A2 | `mngr670584` |
| B2 | `agAsAdA` |

> **Demo credential note:** The credentials above are for the public Guru99 demo environment and may expire or be reset by the site. They should not be reused for any real or production account.

The framework reads the login values from cells **A2** and **B2** of the active worksheet. Do not put real personal, work, or production credentials in this workbook.

## Running the tests

Make sure the virtual environment is active and the `.env` file and Excel workbook are ready. Run commands from the project root.

Run the complete test suite:

```powershell
pytest
```

Run one test by its Pytest function name:

```powershell
pytest tests/test_guru99.py::test_login_page_title -v -s
```

Other test function names are `test_login_page_elements`, `test_successful_login`, `test_manager_home_page_title`, and `test_manager_home_page_links`.

The browser opens for each test and is closed after the test finishes. Pytest's configured options already enable verbose output and print statements; `-v -s` can also be supplied explicitly.

## Test cases and screenshots

The screenshots below document test evidence for each case. Browser and terminal screenshots should be reviewed before committing; crop or blur any sensitive values or account details.

### TC1 — Login page title

- **Test:** `test_login_page_title`
- **Purpose:** Confirms that the login page title matches `LOGIN_PAGE_TITLE` from `.env`.

#### Test case terminal

![TC1 test case terminal output](./screenshots/TC1TestCaseTerminal.png)

#### Test case output

![TC1 test case output](./screenshots/TC1TestCaseoutput.png)

#### HTML report terminal

![TC1 HTML report terminal output](./screenshots/TC1ReportTerminal.png)

#### HTML report output

![TC1 HTML report output](./screenshots/TC1Reportoutput.png)


### TC2 — Login page elements

- **Test:** `test_login_page_elements`
- **Purpose:** Confirms that the User ID field, Password field, LOGIN button, and RESET button are displayed.

#### Test case terminal

![TC2 test case terminal output](./screenshots/TC2TestCaseTerminal.png)

#### Test case output

![TC2 test case output](./screenshots/TC2TestCaseoutput.png)

#### HTML report terminal

![TC2 HTML report terminal output](./screenshots/TC2ReportTerminal.png)

#### HTML report output

![TC2 HTML report output](./screenshots/TC2Reportoutput.png)

### TC3 — Successful login with Excel credentials

- **Test:** `test_successful_login`
- **Purpose:** Reads the credentials from cells A2 and B2 in the workbook, logs in, and checks that the manager page loads with the expected title.

#### Excel credential data

![TC3 Excel credential data](./screenshots/TC3Excel.png)

#### Credentials screenshot

![TC3 credentials](./screenshots/Credentials.png)

#### Test case terminal

![TC3 test case terminal output](./screenshots/TC3TestCaseTerminal.png)

#### Test case output 1

![TC3 test case output 1](./screenshots/TC3TestCaseoutput1.png)

#### Test case output 2

![TC3 test case output 2](./screenshots/TC3TestCaseoutput2.png)

#### HTML report terminal

![TC3 HTML report terminal output](./screenshots/TC3ReportTerminal.png)

#### HTML report output

![TC3 HTML report output](./screenshots/TC3Reportoutput.png)

### TC4 — Manager Home Page title

- **Test:** `test_manager_home_page_title`
- **Purpose:** Logs in and confirms the Manager Home Page title matches `MANAGER_PAGE_TITLE` from `.env`.

#### Test case terminal

![TC4 test case terminal output](./screenshots/TC4TestCaseTerminal.png)

#### Test case output

![TC4 test case output](./screenshots/TC4TestCaseoutput.png)

#### HTML report terminal

![TC4 HTML report terminal output](./screenshots/TC4ReportTerminal.png)

#### HTML report output

![TC4 HTML report output](./screenshots/TC4Report.png)

### TC5 — Manager Home Page links

- **Test:** `test_manager_home_page_links`
- **Purpose:** Logs in and checks that the Manager and New Customer hyperlinks are displayed.

#### Test case terminal

![TC5 test case terminal output](./screenshots/TC5TestCaseTerminal.png)

#### Test case output

![TC5 test case output](./screenshots/TC5TestCaseoutput.png)

#### HTML report terminal

![TC5 HTML report terminal output](./screenshots/TC5ReportTerminal.png)

#### HTML report output

![TC5 HTML report output](./screenshots/TC5Report.png)

### All test cases

#### Complete test suite terminal

![All test cases terminal output](./screenshots/ALLTesTCaseTerminal.png)

#### Complete test suite HTML report

![All test cases HTML report output](./screenshots/TestCaseReport.png)

#### Complete test suite HTML report terminal

![All test cases HTML report terminal output](./screenshots/TestCaseReportTerminal.png)

## HTML reports

Generate a self-contained HTML report with:

```powershell
pytest --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser to review the test results. The `reports/` folder and HTML files are ignored by Git in this project, so generated reports remain local unless you intentionally change the repository's ignore rules.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| `Unsupported browser. Choose chrome or edge.` | Ensure `.env` exists in the project root and `BROWSER` is set to exactly `chrome` or `edge`. |
| `.env` values are missing or the browser does not open the expected page | Check the spelling and values of `BASE_URL`, `LOGIN_PAGE_TITLE`, and `MANAGER_PAGE_TITLE`. |
| Excel workbook/file not found | Create `test_data/TestData.xlsx` in the project root's `test_data` folder. |
| User ID or Password is missing in Excel | Add non-empty values to cells A2 and B2 of the workbook's active worksheet. |
| Login tests fail while the first two tests pass | Confirm the demo credentials are valid and that the external demo site is available. TC3–TC5 require a successful login. |
| Browser driver startup fails | Confirm the browser is installed, internet access is available for Selenium Manager's initial setup, and the browser is up to date. |
| Dependency import errors | Activate the project's virtual environment and reinstall with `python -m pip install -r requirements.txt`. |

## Security

- Do not commit `.env` or `test_data/TestData.xlsx`; both are listed in `.gitignore` because they may contain credentials or private configuration.
- Use only disposable/demo credentials. Never store production or personal account credentials in test data.
- Review screenshots before committing them. Crop, blur, or exclude account identifiers and any sensitive values.
- Test reports may contain page details or execution output. Review them before sharing publicly.
