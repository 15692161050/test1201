import pytest

from selenium import webdriver


class TestRunner:
    data = read_yaml = ('../../examples/web-case-yaml/study.yaml')
    print(data)

    @pytest.mark.parametrize('caseinfo', [data])
    def test_case_excute(self, caseinfo):
        driver = webdriver.Chrome()
        keywords = Keywords(driver)
        print('用例数据', caseinfo)


if __name__ == '__main__':
    pytest.main(['-s', '-v', __file__])
