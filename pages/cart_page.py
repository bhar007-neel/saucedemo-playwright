"""Page Object for the SauceDemo cart page."""

from playwright.sync_api import Page


class CartPage:
    URL = "https://www.saucedemo.com/cart.html"

    def __init__(self, page: Page):
        self.page = page
        self.cart_items = page.locator(".cart_item")
        self.item_names = page.locator(".inventory_item_name")

    def is_loaded(self) -> bool:
        return self.page.url == self.URL

    def get_item_names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def get_item_count(self) -> int:
        return self.cart_items.count()
