from selenium.webdriver.common.by import By

from day03_pom.keyWords.web_keyWords import Keywords


class LoginPage(Keywords):
    username = (By.ID, 'txtname')
    pwdword = (By.ID, 'txtpassword')

    def login(self):
        self.打开浏览器(网址='http://www.baidu.com')
        self.输入内容()

        self.点击元素()
