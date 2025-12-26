import time

from appium import webdriver
from appium.options.android import UiAutomator2Options

options = UiAutomator2Options()
options.platform_name = 'Android'
options.device_name = 'emulator-5554'
options.app_package = 'com.aibrm.app'
options.app_activity = 'com.aibrm.app.MainActivity'
options.automation_name = 'UiAutomator2'
options.auto_web_view = True
# opts.load_capabilities({'platformName': 'Android',
#                         'appium:platformVersion': '9',
#                         'appium:appPackage': 'com.aibrm.app',
#                         'appium:appActivity': 'com.aibrm.app.MainActivity',
#                         'appium:deviceName': 'emulator-5554',
#                         'appium:automationName': 'UiAutomator2'})
driver = webdriver.Remote('http://127.0.0.1:4723', options=options)
time.sleep(8)
driver.quit()
