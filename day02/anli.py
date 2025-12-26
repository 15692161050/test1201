import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get('http://novel-admin.hctestedu.com/login')

user_locate = (By.NAME, 'username')
WebDriverWait(driver, 10).until(EC.visibility_of_element_located(user_locate)).send_keys('测试权限账号')

pwd_locate = (By.NAME, 'password')
WebDriverWait(driver, 10).until(EC.visibility_of_element_located(pwd_locate)).send_keys('ceshiquanxianzhanghao')

time.sleep(5)

while True:
    if input() == 'ok':
        break
login_locate = (By.ID, 'login')
WebDriverWait(driver, 10).until(EC.visibility_of_element_located(login_locate)).click()
