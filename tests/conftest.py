import pytest
from collections.abc import Iterator
from playwright.sync_api import Page, Playwright, sync_playwright

@pytest.fixture(scope='session')


def initialize_browser_state():
    base_url = "https://nikita-filonov.github.io/qa-automation-engineer-ui-course"
    state_path = "browser-state.json"

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto(f"{base_url}/#/auth/registration")

        email_input = page.get_by_test_id("registration-form-email-input")
        email_input.locator("input").fill("user.name@gmail.com")

        username_input = page.get_by_test_id("registration-form-username-input")
        username_input.locator("input").fill("username")

        password_input = page.get_by_test_id("registration-form-password-input")
        password_input.locator("input").fill("password")

        page.get_by_test_id("registration-page-registration-button").click()
        context.storage_state(path=state_path) 
        browser.close()




@pytest.fixture
def chromium_page_with_state(
    initialize_browser_state, playwright: Playwright
) -> Iterator[Page]:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(storage_state="browser-state.json")
    page = context.new_page()

    yield page

    context.close()
    browser.close()


pytest_plugins = (
    "fixtures.pages"
)