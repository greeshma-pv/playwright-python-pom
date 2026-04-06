# Playwright Python POM Framework

Automation framework built with Playwright + Python + pytest using Page Object Model.

## Tech Stack
- Python 3.9
- Playwright
- pytest + pytest-html
- Page Object Model

## Applications Automated
- **Sauce Demo** (https://www.saucedemo.com) — Login, Products, Cart, Checkout
- **TodoMVC** (https://todomvc.com) — Add, Complete, Delete todos

## How to Run

### Install dependencies
```bash
pip install -r requirements.txt
playwright install
```

### Run all tests
```bash
pytest -v
```

### Run Sauce Demo tests only
```bash
pytest tests/test_login.py tests/test_products.py tests/test_cart.py tests/test_checkout.py -v
```

### Run with HTML report
```bash
pytest --html=reports/report.html --self-contained-html
```

## Test Results
All 9 Sauce Demo tests passing ✅