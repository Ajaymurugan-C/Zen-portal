from playwright.sync_api import sync_playwright, TimeoutError
import pytest


class LoginPage:

    def __init__(self, page):
        self.page = page

        # Replace these locators with actual Zen Portal locators
        self.username = "#username"
        self.password = "#password"
        self.submit = "#submit"
        self.logout = "#logout"

    def login(self, user, pwd):
        try:
            self.page.locator(self.username).wait_for(state="visible", timeout=5000)
            self.page.fill(self.username, user)
            self.page.fill(self.password, pwd)
            self.page.click(self.submit)

        except TimeoutError:
            pytest.fail("Login elements not found")

    def logout_portal(self):
        try:
            self.page.locator(self.logout).wait_for(state="visible", timeout=5000)
            self.page.click(self.logout)

        except TimeoutError:
            pytest.fail("Logout button not found")


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Replace with actual Zen Portal URL
        page.goto("https://v2.zenclass.in")

        yield page

        browser.close()


def test_successful_login(page):
    login = LoginPage(page)

    login.login("ajayofficial1810@gmail.com", "AjayMurugan@123")

    assert page.url != "https://your-zen-portal-url.com"


def test_unsuccessful_login(page):
    login = LoginPage(page)

    login.login("ajayofficial@gmail.com", "ajaymurugan@123")

    # Replace with actual error locator
    assert page.locator(".error").is_visible()


def test_username_password_fields(page):
    login = LoginPage(page)

    assert page.locator(login.username).is_visible()
    assert page.locator(login.password).is_visible()


def test_submit_button(page):
    login = LoginPage(page)

    assert page.locator(login.submit).is_enabled()


def test_logout(page):
    login = LoginPage(page)

    login.login("ajayofficial1810@gmail.com", "AjayMurugan@123")
    login.logout_portal()

    assert page.locator(login.username).is_visible()