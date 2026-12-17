"""Pytest fixtures, cross-browser parametrization and test evidence."""
import logging
import time

import pytest
from selenium.common.exceptions import WebDriverException

from config.settings import Settings
from pages.login_page import LoginPage
from utilities.browser_factory import BrowserFactory
from utilities.excel_utils import ExcelUtils

LOGGER = logging.getLogger(__name__)


def pytest_configure(config):
    try:
        config._guru_settings = Settings.load()
    except ValueError as exc:
        raise pytest.UsageError(str(exc)) from exc


def pytest_generate_tests(metafunc):
    if "browser_name" in metafunc.fixturenames:
        browsers = metafunc.config._guru_settings.browsers
        metafunc.parametrize("browser_name", browsers, ids=browsers)


@pytest.fixture(scope="session")
def settings(pytestconfig):
    return pytestconfig._guru_settings


@pytest.fixture
def credentials(settings):
    return ExcelUtils.read_credentials(settings.data_file, settings.data_sheet)


@pytest.fixture
def driver(browser_name, settings, request):
    LOGGER.info("Launching %s for %s", browser_name, request.node.name)
    browser = BrowserFactory.create(browser_name, settings)
    try:
        browser.set_page_load_timeout(settings.page_load_timeout)
        yield browser
        if not settings.headless:
            LOGGER.info("Keeping browser visible for %s seconds for manual viewing", settings.browser_hold)
            time.sleep(settings.browser_hold)
    finally:
        try:
            browser.quit()
        except WebDriverException:
            LOGGER.warning("WebDriver quit failed for %s", browser_name)
        LOGGER.info("Browser session closed: %s", browser_name)


@pytest.fixture
def login_page(driver, settings):
    return LoginPage(driver, settings.wait_time).open(settings.base_url)


@pytest.fixture
def logged_in_page(login_page, credentials, settings):
    """Authenticate afresh for each test; never depend on test execution order."""
    login_page.enter_credentials(credentials)
    if not login_page.credentials_match(credentials):
        pytest.fail("Login fields did not retain the Excel credential values.", pytrace=False)
    manager_page = login_page.submit()
    if not manager_page.is_loaded(settings.base_url, settings.manager_path):
        pytest.fail("Login did not navigate to the configured manager page.", pytrace=False)
    return manager_page


def pytest_html_report_title(report):
    report.title = "Guru99 Bank | SDET Capstone Automation Report"


