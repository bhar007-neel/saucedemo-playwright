"""Add-to-cart flow tests for saucedemo.com."""

import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

BACKPACK_SLUG = "sauce-labs-backpack"
BACKPACK_NAME = "Sauce Labs Backpack"


@pytest.fixture
def logged_in_page(page: Page, credentials: dict) -> Page:
    """Log in with the standard user before each cart test."""
    login = LoginPage(page)
    login.load()
    login.login(credentials["username"], credentials["password"])
    expect(page).to_have_url(InventoryPage.URL)
    return page


def test_add_single_item_updates_badge(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)

    assert inventory.get_cart_count() == 0, "Cart should start empty"
    inventory.add_item_to_cart(BACKPACK_SLUG)
    assert inventory.get_cart_count() == 1, "Cart badge should show 1 item"


def test_added_item_appears_in_cart(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_item_to_cart(BACKPACK_SLUG)
    inventory.open_cart()

    cart = CartPage(logged_in_page)
    expect(logged_in_page).to_have_url(CartPage.URL)
    assert cart.get_item_count() == 1
    assert BACKPACK_NAME in cart.get_item_names()


def test_add_multiple_items(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_item_to_cart(BACKPACK_SLUG)
    inventory.add_item_to_cart("sauce-labs-bike-light")
    inventory.open_cart()

    cart = CartPage(logged_in_page)
    names = cart.get_item_names()
    assert cart.get_item_count() == 2
    assert BACKPACK_NAME in names
    assert "Sauce Labs Bike Light" in names
