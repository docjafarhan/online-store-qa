from playwright.sync_api import expect


def test_c07_full_purchase(store):
    store.add("Headphones")
    store.open_cart()
    store.page.get_by_role("link", name="Go to checkout").click()
    store.page.get_by_label("Full name").fill("Test Buyer")
    store.page.get_by_label("Email").fill("buyer@example.com")
    store.page.get_by_role("button", name="Place order").click()
    expect(store.page.get_by_role("heading", name="Thank you for your order")).to_be_visible()
    expect(store.page.get_by_text("Total charged: $94.59")).to_be_visible()
    expect(store.page.get_by_role("link", name="Cart (0)")).to_be_visible()
