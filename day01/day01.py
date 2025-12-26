# from time import sleep
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get('http://novel.hctestedu.com/')
user_el = (By.ID, 'txtUName')
el = WebDriverWait(driver, 10).until(EC.presence_of_element_located(user_el))
el.send_keys('15574113907')

pwd_el = (By.ID, 'txtPassword')
el = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(pwd_el))
el.send_keys('123456')

login_btn = (By.XPATH, '//*[@id="btnLogin"]')
el = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(login_btn))
el.click()

# driver.find_element(By.ID, "searchKey").send_keys("云上")
# driver.find_element(By.CLASS_NAME, 's_int').send_keys("天天向上")
# driver.find_element()
# driver.find_element(By.TAG_NAME, "input").send_keys("天天向上")
# driver.find_element(By.LINK_TEXT, "全部作品").click()  # 作用于a标签
# driver.find_element(By.PARTIAL_LINK_TEXT, "全部").click()
# driver.find_element(By.CSS_SELECTOR, "#searchKey").send_keys("天天向上")
time.sleep(5)
driver.quit()
