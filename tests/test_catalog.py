from playwright.sync_api import expect


def test_c01_search(store):
    store.page.get_by_label("Search").fill("mouse")
    store.page.get_by_role("button", name="Apply").click()
    expect(store.products).to_have_count(1)
    expect(store.products).to_contain_text("Wireless Mouse")


def test_c02_out_of_stock_cannot_be_added(store):
    speaker = store.page.get_by_role("article", name="Smart Speaker")
    expect(speaker.get_by_role("button", name="Out of stock")).to_be_disabled()


def test_c03_sort_price_low_to_high(store):
    store.page.get_by_label("Sort by").select_option("Price: low to high")
    store.page.get_by_role("button", name="Apply").click()
    expect(store.products.get_by_role("heading")).to_have_text([
        "USB-C Cable",
        "Wireless Mouse",
        "Smart Speaker",
        "Headphones",
        "Mechanical Keyboard",
    ])
