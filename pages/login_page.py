"""Login page locators and actions; assertions live in the test layer."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.manager_page import ManagerPage
from utilities.excel_utils import Credentials


class LoginPage(BasePage):
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN = (By.NAME, "btnLogin")
    RESET = (By.NAME, "btnReset")
    USER_ID_LABEL = (By.XPATH, "//td[normalize-space()='UserID']")
    PASSWORD_LABEL = (By.XPATH, "//td[normalize-space()='Password']")

    def open(self, url: str):
        self.driver.get(url)
        return self

    def enter_credentials(self, credentials: Credentials):
        self.fill(self.USER_ID, credentials.user_id)
        self.fill(self.PASSWORD, credentials.password)

    def credentials_match(self, credentials: Credentials) -> bool:
        return (self.value(self.USER_ID) == credentials.user_id
                and self.value(self.PASSWORD) == credentials.password)

    def submit(self) -> ManagerPage:
        self.click(self.LOGIN)
        return ManagerPage(self.driver, self.timeout)

    def user_id_is_present(self) -> bool:
        return (self.is_visible(self.USER_ID) and self.is_visible(self.USER_ID_LABEL)
                and self.visible(self.USER_ID).get_attribute("type") == "text")

    def password_is_present(self) -> bool:
        return (self.is_visible(self.PASSWORD) and self.is_visible(self.PASSWORD_LABEL)
                and self.visible(self.PASSWORD).get_attribute("type") == "password")

    def login_button_is_present(self) -> bool:
        return self.is_visible(self.LOGIN) and self.value(self.LOGIN) == "LOGIN"

    def reset_button_is_present(self) -> bool:
        return self.is_visible(self.RESET) and self.value(self.RESET) == "RESET"
