from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

from automation.actions import scroll_down, scroll_to_bottom
from automation.screenshot import take_screenshot


class SeleniumBot:

    def __init__(self, headless=False):

        options = Options()

        if headless:
            options.add_argument("--headless")

        options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(options=options)


    def open(self, url):
        self.driver.get(url)


    def scroll(self):
        scroll_down(self.driver)


    def scroll_full(self):
        scroll_to_bottom(self.driver)


    def screenshot(self):
        return take_screenshot(self.driver)


    def close(self):
        self.driver.quit()