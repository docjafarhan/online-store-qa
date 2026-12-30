import pytest
from playwright.sync_api import expect


def test_c04_add_updates_cart_count(store):
    store.add("Wireless Mouse")
    expect(store.status).to_have_text("Wireless Mouse added to cart")
    expect(store.page.get_by_role("link", name="Cart (1)")).to_be_visible()


# Worked out by hand. Tax is 8.25%. Shipping is $7.99, and free from $100.
@pytest.mark.parametrize("product,qty,shipping,tax,total", [
    ("Wireless Mouse", 1, "$7.99", "$2.06", "$35.05"),
    ("Wireless Mouse", 4, "$0.00", "$8.25", "$108.25"),     # exactly $100: the boundary
])
def test_c05_totals(store, product, qty, shipping, tax, total):
    store.add(product)
    store.open_cart()
    store.set_quantity(product, qty)
    expect(store.amount("shipping")).to_have_text(shipping)
    expect(store.amount("tax")).to_have_text(tax)
    expect(store.amount("total")).to_have_text(total)


def test_c06_quantity_zero_removes_item(store):
    store.add("USB-C Cable")
    store.open_cart()
    store.set_quantity("USB-C Cable", 0)
    expect(store.page.get_by_text("Your cart is empty")).to_be_visible()
