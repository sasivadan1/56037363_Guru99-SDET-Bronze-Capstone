"""Centralized WebDriver construction; Selenium Manager resolves drivers."""
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import Settings


class BrowserFactory:
    @staticmethod
    def create(browser_name: str, settings: Settings) -> WebDriver:
        if browser_name == "chrome":
            options = webdriver.ChromeOptions()
            constructor = webdriver.Chrome
        elif browser_name == "edge":
            options = webdriver.EdgeOptions()
            constructor = webdriver.Edge
        else:
            raise ValueError(f"Unsupported browser: {browser_name}")

        options.add_argument("--window-size=1440,1000")
        if settings.headless:
            options.add_argument("--headless=new")
        return constructor(options=options)
