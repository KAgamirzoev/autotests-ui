import pytest
from playwright.sync_api import sync_playwright,Page 
from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.courses_list_page import CoursesListPage
from pages.create_course_page import CreateCoursePage




@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page=page)

@pytest.fixture(scope="function")
def registration_page(page: Page) -> RegistrationPage:
    return RegistrationPage(page=page)

@pytest.fixture(scope="function")
def dashboard_page(page: Page) -> DashboardPage:
    return DashboardPage(page=page)

@pytest.fixture
def courses_list_page(chromium_page_with_state: Page):
    return CoursesListPage(page=chromium_page_with_state)

@pytest.fixture
def create_course_page(chromium_page_with_state: Page):
    return CreateCoursePage(page=chromium_page_with_state)

