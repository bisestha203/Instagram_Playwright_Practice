
from playwright.sync_api import Page, expect


def test_username_field_is_visible(page: Page):
    page.goto("https://www.instagram.com/")

    username = page.locator('input[name="username"]')

    expect(username).to_be_visible()


def test_password_field_is_visible(page: Page):
    page.goto("https://www.instagram.com/")

    password = page.locator('input[name="password"]')

    expect(password).to_be_visible()


def test_login_button_is_visible(page: Page):
    page.goto("https://www.instagram.com/")

    login_button = page.get_by_role(
        "button",
        name="Log in"
    )

    expect(login_button).to_be_visible()
