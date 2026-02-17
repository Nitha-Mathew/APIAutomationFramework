import pytest
import allure


@allure.title("Verify positive testcase")
def test_sample_postive():
    assert True==True

@allure.title("Verify negative testcase")
def test_sample_negative():
    assert False== True