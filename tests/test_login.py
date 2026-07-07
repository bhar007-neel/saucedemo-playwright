"""Login flow tests for saucedemo.com."""

from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login_lands_on_inventory(page: Page, credentials: dict):
    login = LoginPage(page)
    login.load()
    login.login(credentials["username"], credentials["password"])

    inventory = InventoryPage(page)
    expect(page).to_have_url(InventoryPage.URL)
    assert inventory.is_loaded(), "Inventory page did not load after valid login"


def test_invalid_password_shows_error(page: Page, credentials: dict):
    login = LoginPage(page)
    login.load()
    login.login(credentials["username"], "wrong_password")

    expect(login.error_message).to_be_visible()
    assert "Username and password do not match" in login.get_error_text()


def test_locked_out_user_is_blocked(page: Page):
    login = LoginPage(page)
    login.load()
    login.login("locked_out_user", "secret_sauce")

    expect(login.error_message).to_be_visible()
    assert "locked out" in login.get_error_text()
