import pytest
from playwright.sync_api import expect, sync_playwright


@pytest.mark.regression
@pytest.mark.courses
def test_empty_courses_list(tmp_path):
    base_url = "https://nikita-filonov.github.io/qa-automation-engineer-ui-course"
    state_path = tmp_path / "browser-state.json"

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

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(storage_state=state_path)
        page = context.new_page()
        page.goto(f"{base_url}/#/courses")

        courses_title = page.get_by_test_id("courses-list-toolbar-title-text")
        expect(courses_title).to_be_visible()
        expect(courses_title).to_have_text("Courses")

        check_icon = page.get_by_test_id("courses-list-empty-view-icon")
        expect(check_icon).to_be_visible()

        empty_view_title = page.get_by_test_id("courses-list-empty-view-title-text")
        expect(empty_view_title).to_be_visible()
        expect(empty_view_title).to_have_text("There is no results")

        empty_view_description = page.get_by_test_id(
            "courses-list-empty-view-description-text"
        )
        expect(empty_view_description).to_be_visible()
        expect(empty_view_description).to_have_text(
            "Results from the load test pipeline will be displayed here"
        )
