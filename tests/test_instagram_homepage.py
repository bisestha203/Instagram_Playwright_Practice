
import re
from playwright.sync_api import Page, expect


def test_instagram_homepage_title(page: Page):
    page.goto(
        "https://www.instagram.com/",
        wait_until="domcontentloaded"
    )

    expect(page).to_have_title(
        re.compile("Instagram", re.IGNORECASE)
    )
