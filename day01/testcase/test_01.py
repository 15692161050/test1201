from selenium import webdriver

driver = webdriver.Chrome
driver.get('http://www.baidu.com')

# @pytest.mark.smoke
# def test_01():
#     logging.info('执行test')
#     pass
