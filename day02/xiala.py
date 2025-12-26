from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()

driver.get()
driver.maximize_window()  # 窗口最大化
sel = driver.find_element(By.ID, 'select')
select = Select(sel)
select.select_by_index(2)
select.select_by_value('option2')
select.select_by_visible_text('选项2')
