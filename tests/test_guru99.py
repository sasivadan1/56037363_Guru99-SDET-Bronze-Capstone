"""Five assignment test cases, parameterized by browser in conftest.py."""
import logging

import pytest

LOGGER = logging.getLogger(__name__)
pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_tc01_login_page_title(login_page, settings):
    LOGGER.info("TC-1: Verify login page title")
    assert login_page.has_title(settings.login_title), (
        f"Expected {settings.login_title!r}; actual {login_page.title!r}"
    )


@pytest.mark.smoke
def test_tc02_login_page_ui(login_page):
    LOGGER.info("TC-2: Verify the four login page UI elements")
    checks = {
        "UserID text field": login_page.user_id_is_present(),
        "Password field": login_page.password_is_present(),
        "LOGIN button": login_page.login_button_is_present(),
        "RESET button": login_page.reset_button_is_present(),
    }
    missing = [name for name, present in checks.items() if not present]
    assert not missing, f"Missing or incorrect login UI elements: {', '.join(missing)}"


@pytest.mark.smoke
def test_tc03_successful_login(login_page, credentials, settings):
    LOGGER.info("TC-3: Populate Excel credentials and validate successful login")
    login_page.enter_credentials(credentials)
    # Do not expose credential values in pytest assertion introspection.
    if not login_page.credentials_match(credentials):
        pytest.fail("User ID or password field did not retain the Excel value.", pytrace=False)
    manager_page = login_page.submit()
    assert manager_page.is_loaded(settings.base_url, settings.manager_path), (
        "Successful login did not navigate to the manager home page."
    )
    assert manager_page.manager_link_is_present(), "Manager navigation link is not visible."


def test_tc04_manager_page_title(logged_in_page, settings):
    LOGGER.info("TC-4: Verify manager home page title")
    assert logged_in_page.has_title(settings.manager_title), (
        f"Expected {settings.manager_title!r}; actual {logged_in_page.title!r}"
    )


def test_tc05_manager_page_ui(logged_in_page):
    LOGGER.info("TC-5: Verify Manager and New Customer hyperlinks")
    checks = {
        "Manager": logged_in_page.manager_link_is_present(),
        "New Customer": logged_in_page.new_customer_link_is_present(),
    }
    missing = [name for name, present in checks.items() if not present]
    assert not missing, f"Missing manager hyperlinks: {', '.join(missing)}"
