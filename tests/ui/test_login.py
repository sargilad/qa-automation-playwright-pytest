import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


def test_valid_login_opens_inventory(page: Page):
    login = LoginPage(page).open()
    login.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".inventory_item")).to_have_count(6)


def test_locked_out_user_sees_error(page: Page):
    login = LoginPage(page).open()
    login.login("locked_out_user", "secret_sauce")
    login.expect_error("Sorry, this user has been locked out")


@pytest.mark.parametrize(
    "user,password,message",
    [
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_invalid_login_shows_error(page: Page, user, password, message):
    login = LoginPage(page).open()
    login.login(user, password)
    login.expect_error(message)
