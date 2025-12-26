from selenium import webdriver

from day03_pom.page.loginPage import LoginPage


class TestCase:
    def test_login(self):
        driver = webdriver.Chrome()

        self.login_page = LoginPage(driver)
