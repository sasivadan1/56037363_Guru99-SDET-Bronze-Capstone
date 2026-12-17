"""Manager home page locators and navigation checks."""
from urllib.parse import urlsplit

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ManagerPage(BasePage):
    MANAGER = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER = (By.LINK_TEXT, "New Customer")

    def is_loaded(self, base_url: str, expected_path: str) -> bool:
        expected_host = urlsplit(base_url).hostname

        def on_manager_page(driver):
            current = urlsplit(driver.current_url)
            return (current.hostname == expected_host
                    and current.path.lower() == expected_path.lower())

        try:
            self.wait.until(on_manager_page)
            return True
        except TimeoutException:
            return False

    def manager_link_is_present(self) -> bool:
        return self.is_visible(self.MANAGER)

    def new_customer_link_is_present(self) -> bool:
        return self.is_visible(self.NEW_CUSTOMER)
