import pytest
from playwright.sync_api import Page

from pages.registration_page import RegistrationPage


@pytest.mark.parametrize(
    "email, username, password",
    [("tester@example.com", "username", "password")],
)
def test_successful_registration(
    registration_page:RegistrationPage, email: str, username: str, password: str):
    registration_page.visit(
        "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/"
        "#/auth/registration"
    )
    registration_page.fill_registration_form_input(
        email=email, username=username, password=password
    )
    registration_page.click_registration_button()
    