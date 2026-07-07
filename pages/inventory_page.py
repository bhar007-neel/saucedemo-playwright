"""Page Object for the SauceDemo inventory (products) page."""

from playwright.sync_api import Page


class InventoryPage:
    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def is_loaded(self) -> bool:
        return self.page.url == self.URL and self.title.inner_text() == "Products"

    def add_item_to_cart(self, item_slug: str) -> None:
        """Add an item by its data-test slug, e.g. 'sauce-labs-backpack'."""
        self.page.locator(f"[data-test='add-to-cart-{item_slug}']").click()

    def get_cart_count(self) -> int:
        if self.cart_badge.count() == 0:
            return 0
        return int(self.cart_badge.inner_text())

    def open_cart(self) -> None:
        self.cart_link.click()
