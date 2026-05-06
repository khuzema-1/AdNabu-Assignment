# AdNabu QA Assignment

Python + Selenium automation for the AdNabu Test Store.

---

## Project Structure

```
AdNabu Assignment/
├── pages/
│   ├── base_page.py
│   ├── password_page.py
│   ├── home_page.py
│   ├── product_page.py
│   └── cart_page.py
├── tests/
│   └── test_search_add_to_cart.py
├── conftest.py
├── config.py
├── requirements.txt
└── TEST_CASES.md
```

---

## Setup

**Requirements:** Python 3.9+, Google Chrome

```bash
pip install -r requirements.txt
```

`webdriver-manager` handles ChromeDriver automatically — no manual setup needed.

---

## Running the tests

```bash
pytest tests/ -v
```

### With HTML report

```bash
pip install pytest-html
pytest tests/ -v --html=report.html --self-contained-html
```

---

## What's automated

Search for a product and add it to cart:

- Unlocks the password-protected store
- Opens the search modal and types the search term
- Clicks the first product from the predictive dropdown
- Adds it to cart and verifies the product appears in the cart drawer

All waits use `WebDriverWait` + `expected_conditions` — no `time.sleep()`.

---

## Config

Update `config.py` if the store URL, password, or search term changes:

```python
STORE_URL = "https://adnabu-store-assignment1.myshopify.com"
STORE_PASSWORD = "AdNabuQA"
SEARCH_TERM = "Snowboard"
BROWSER_TIMEOUT = 15
```
