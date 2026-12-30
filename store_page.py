"""Page Object for Demo Gadget Store."""


class StorePage:
    def __init__(self, page):
        self.page = page
        self.status = page.get_by_role("status")
        self.products = page.get_by_role("article")

    def open(self):
        self.page.goto("/")
        return self

    def add(self, product):
        self.page.get_by_role("article", name=product).get_by_role("button", name="Add to cart").click()

    def open_cart(self):
        self.page.get_by_role("link", name="Cart (").click()

    def set_quantity(self, product, qty):
        row = self.page.get_by_role("row").filter(has_text=product)
        row.get_by_label("Quantity").fill(str(qty))
        row.get_by_role("button", name="Update").click()

    def apply_coupon(self, code):
        self.page.get_by_label("Coupon").fill(code)
        self.page.get_by_role("button", name="Apply coupon").click()

    def amount(self, name):
        """name: subtotal, discount, shipping, tax or total"""
        return self.page.get_by_test_id(name)
