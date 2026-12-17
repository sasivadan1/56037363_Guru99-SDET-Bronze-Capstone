"""Reusable Selenium interactions with explicit synchronization."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, value: str):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(value)

    def value(self, locator) -> str:
        return self.visible(locator).get_property("value")

    def is_visible(self, locator) -> bool:
        try:
            self.visible(locator)
            return True
        except TimeoutException:
            return False

    def has_title(self, expected: str) -> bool:
        try:
            self.wait.until(EC.title_is(expected))
            return True
        except TimeoutException:
            return False

    @property
    def title(self) -> str:
        return self.driver.title
