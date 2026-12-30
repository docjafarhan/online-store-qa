# Online Store Test Automation

Automated browser tests for a small demo electronics store, written in Python with Playwright and Pytest.
They cover search, sorting, stock, the cart, price calculations and checkout.

> The store is fictional. It takes no real payments and stores no customer data.

![Demo store product page](docs/app.png)

## Results

8 of 8 test runs pass in Chromium (December 30, 2026). C05 runs twice, once for each order size.

| ID | Test | What it confirms | Result |
|---|---|---|---|
| C01 | Search | Only the matching product appears | Pass |
| C02 | Out of stock | A sold-out product cannot be added to the cart | Pass |
| C03 | Sort by price | Products appear from cheapest to most expensive | Pass |
| C04 | Add to cart | The message and the cart count update | Pass |
| C05 | Order totals | Shipping, tax and total are right for $25 and $100 orders | Pass |
| C06 | Quantity zero | The item is removed and the cart is empty | Pass |
| C07 | Full purchase | An order goes from product page to confirmation | Pass |

C05 checks the exact point where shipping becomes free: an order of $100.
The expected amounts were worked out by hand instead of copied from the store.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

The tests start the store themselves. To watch them in a browser, run `pytest -v --headed --slowmo 500`.

To open the store yourself, run `python app.py` and go to http://127.0.0.1:5052.

## Files

| Path | Contents |
|---|---|
| `app.py`, `templates/` | The demo store, built with Flask |
| `store_page.py` | Page Object: how the tests find things on the page, kept in one place |
| `tests/` | The tests |
| `conftest.py` | Starts the store and clears orders before each test |
| `.github/workflows/tests.yml` | Runs the tests on GitHub after each change |

## About this project

This is a training project. The store and its tests were prepared with an AI assistant (Claude), following
exercises I completed on another practice store: sorting, removing a cart item and out-of-stock products.

Jafar Al Sharab (Doc J)
