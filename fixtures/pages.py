import pytest
from playwright.sync_api import sync_playwright,Page 
from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage

@pytest.fixture
def login_page(chromium_page: Page) -> LoginPage:
    return LoginPage(page=chromium_page)

@pytest.fixture(scope="function")
def registration_page(page: Page) -> RegistrationPage:
    return RegistrationPage(page=page)






