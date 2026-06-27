# 🧪 Phase 3 – Selenium Automation (Lessons 11–20)
### Website under test: https://www.saucedemo.com/

---

## 📁 Project Structure

```
selenium_phase3/
│
├── pages/                    ← Page Object Model classes
│   ├── base_page.py          ← Lesson 14: Parent class (shared helpers)
│   ├── login_page.py         ← Lesson 15: Login page + locators
│   ├── inventory_page.py     ← Lesson 17: Products page + XPath
│   ├── cart_page.py          ← Lesson 16: Cart page
│   └── checkout_page.py      ← Lesson 19: Checkout form
│
├── tests/                    ← All pytest test files
│   ├── test_login.py         ← Lessons 11-12: Login tests
│   ├── test_inventory.py     ← Lessons 13-15: Products + sort
│   ├── test_cart.py          ← Lessons 16-17: Cart tests
│   └── test_checkout.py      ← Lessons 18-20: Full E2E checkout
│
├── utils/
│   └── test_data.py          ← Centralised test data (users, products)
│
├── screenshots/              ← Auto-created when tests run
├── reports/                  ← HTML report saved here
├── conftest.py               ← Lessons 11-13: Browser + screenshot fixtures
├── pytest.ini                ← pytest settings
└── requirements.txt          ← Python packages to install
```

---

## 🎓 What Each Lesson Covers

| Lesson | File | Topic |
|--------|------|-------|
| 11 | `conftest.py`, `test_login.py` | Pytest basics, fixtures, first test |
| 12 | `conftest.py` | Browser setup/teardown, Chrome options |
| 13 | `conftest.py` | Auto-screenshot on failure |
| 14 | `base_page.py`, `utils/test_data.py` | Page Object Model, centralised data |
| 15 | `login_page.py`, `inventory_page.py` | Locators (ID, CSS, XPath, class) |
| 16 | `base_page.py`, `test_login.py` | Screenshots (manual + on-failure) |
| 17 | `inventory_page.py` | XPath locators, sort dropdown (Select) |
| 18 | `cart_page.py`, `test_cart.py` | Multi-page flows, cart assertions |
| 19 | `checkout_page.py`, `test_checkout.py` | Form validation, multi-step forms |
| 20 | `test_checkout.py` | Full E2E test, confirmation assertion |

---

## 🚀 Step-by-Step Setup (Beginner Instructions)

### Step 1 – Install Python
Check if Python is installed:
```bash
python --version
# Should show: Python 3.9 or higher
```
If not installed → download from https://python.org/downloads/

---

### Step 2 – Install Google Chrome
Download Chrome from https://www.google.com/chrome/
(webdriver-manager will auto-download the matching ChromeDriver for you)

---

### Step 3 – Open your terminal / command prompt

**Windows:** Press Win + R, type `cmd`, press Enter
**Mac:** Press Cmd + Space, type `Terminal`, press Enter

---

### Step 4 – Navigate to the project folder
```bash
cd path/to/selenium_phase3
# Example: cd C:\Users\YourName\Downloads\selenium_phase3
```

---

### Step 5 – Create a virtual environment (keeps packages isolated)
```bash
python -m venv venv
```

Activate it:
```bash
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```
You'll see `(venv)` appear in your terminal — that means it's working ✅

---

### Step 6 – Install all required packages
```bash
pip install -r requirements.txt
```
This installs: Selenium, pytest, webdriver-manager, pytest-html

---

### Step 7 – Run ALL tests
```bash
pytest
```
You'll see output like:
```
tests/test_login.py::TestLogin::test_valid_login_redirects_to_inventory PASSED
tests/test_login.py::TestLogin::test_locked_out_user_sees_error PASSED
...
```

---

### Step 8 – View the HTML Report
After tests run, open this file in your browser:
```
reports/report.html
```
It shows a beautiful table of all tests with pass/fail status.

---

## 🎯 Useful Commands

```bash
# Run only login tests
pytest tests/test_login.py

# Run only one specific test
pytest tests/test_login.py::TestLogin::test_valid_login_redirects_to_inventory

# Run with print output visible
pytest -s

# Run and stop at first failure
pytest -x

# Run tests matching a keyword
pytest -k "cart"
```

---

## 🔍 Key Concepts Explained Simply

### What is a Fixture? (Lessons 11-12)
A fixture is a helper function that runs BEFORE and AFTER each test.
Our `driver` fixture opens Chrome → runs the test → closes Chrome.

### What is the Page Object Model? (Lesson 14)
Instead of writing `driver.find_element(By.ID, "username")` in every test,
we create a `LoginPage` class with a `login()` method.
Tests become readable like English: `login_page.login("user", "pass")`

### What are Locators? (Lesson 15)
Locators tell Selenium HOW to find an element:
- `By.ID` → finds `<input id="username">`
- `By.CLASS_NAME` → finds `<div class="product">`
- `By.CSS_SELECTOR` → finds elements using CSS rules
- `By.XPATH` → navigates the HTML tree like a file path

### What are Waits? (Lesson 15)
Web pages load dynamically. Waits tell Selenium:
"Keep checking for this element every 500ms, for up to 10 seconds."
Without waits → tests fail randomly because elements haven't appeared yet.

---

## 📸 Screenshots
- **Manual:** Call `page.take_screenshot("my_name")` anywhere in a test
- **Automatic:** Any FAILED test automatically saves a screenshot to `screenshots/`

---

## 🧪 Test Accounts (provided by saucedemo.com)

| Username | Password | Notes |
|----------|----------|-------|
| standard_user | secret_sauce | Normal user ✅ |
| locked_out_user | secret_sauce | Cannot login ❌ |
| problem_user | secret_sauce | Broken images 🖼️ |
| performance_glitch_user | secret_sauce | Slow loading ⏳ |
