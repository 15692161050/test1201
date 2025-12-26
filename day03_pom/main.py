import os

import pytest
# 执行用例
from allure_combine import combine_allure

if __name__ == '__main__':
    pytest.main(['-vs', './test_case/login.py'])

if __name__ == '__main__':
    pytest_args = ['-v', '-s', '--capture=sys', '--clean-alluredir', '--alluredir=allure_results',
                   './test_case/login.py']
    pytest.main(pytest_args)
    os.system('allure generate -c -o allure_report --clean')
combine_allure('allure_report')
