from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class Keywords:
    def __int__(self, webdriver: WebDriver):
        self.driver = webdriver

    def wait_for_element(self, locator):
        try:
            ele = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
            return ele
        except Exception as e:
            print(e)

    def find_element(self, **kwargs):
        locator = (kwargs['定位方式'], kwargs['目标对象'])
        self.wait_for_element(locator)

    def 打开浏览器(self, **kwargs):
        self.driver.get(kwargs['网址'])

    def maxmize_window(self):
        self.driver.maximize_window()

    def quit(self):
        self.driver.quit()
