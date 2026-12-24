# SauceDemo – Selenium Automation Testing

## Project Overview
This project contains UI automation tests for the SauceDemo e-commerce application using Python, Selenium WebDriver and Pytest.

The project follows the Page Object Model (POM) design pattern to improve code reusability and maintainability.

## Technologies Used
- Python
- Selenium WebDriver
- Pytest
- pytest-html
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
qa_automation/
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── order_confirmation_page.py
│
├── tests/
│   ├── test_login_pom.py
│   ├── test_alerts.py
│   ├── test_windows.py
│   ├── test_iframe.py
│   └── test_csv_data.py
│
├── conftest.py
├── pytest.ini
└── .gitignore
```

## Test Scenarios Covered

- Login functionality
- Add and remove products from cart
- End-to-end checkout flow
- Product sorting by price and name
- JavaScript alerts and confirmation dialogs
- Multiple browser windows
- iFrame handling
- Pytest fixtures and parametrization
- CSV test-data reading
- Explicit waits and exception handling

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/Lokeshwar26/SauceDemo-Selenium-Pytest.git
```

2. Navigate to the project directory:

```bash
cd SauceDemo-Selenium-Pytest
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment (Windows):

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install selenium pytest pytest-html
```

## Execute Tests

Run the test suite:

```bash
python -m pytest -v
```

Generate an HTML test report:

```bash
python -m pytest -v --html=report.html --self-contained-html
```

## Application Under Test

https://www.saucedemo.com/

## Author

Lokeshwar Reddy

GitHub: https://github.com/Lokeshwar26 
Feature branch practice - Login testing improvements.
Feature branch practice - Cart testing improvements.