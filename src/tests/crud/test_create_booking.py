import logging

import pytest
import allure
from src.modules.wrapper.api_request_wrapper import *
from src.endpoints.api_constants import API_constants
from src.utils.utils import Utils
from src.modules.payload_manager.payload_manager import *
from src.modules.verification.common_verification import *
import logging

class TestCreatebooking:

    @pytest.mark.positive
    #@allure.title()
    #@allure.description()
    def test_create_booking_positive(self):
        LOGGER=logging.getLogger(__name__)
        LOGGER.info(" Test Started...")
        response=post_request(url=API_constants().create_booking_url(),
        auth=None,
        headers=Utils().common_headers_json(),
        payload=payload_create_booking(),
        in_json=False)
        verify_http_status_code(response, expected_data=200)
        verify_json_key_for_not_null(response.json()["bookingid"])

    def test_create_booking_negative_tc1(self): #payload not given to post
        response=post_request(url=API_constants().create_booking_url(),
        auth=None,
        headers=Utils().common_headers_json(),
        payload={},
        in_json=False)
        verify_http_status_code(response, expected_data=500)


    def test_create_booking_negative_tc2(self): #incorrect payload
        response=post_request(url=API_constants().create_booking_url(),
        auth=None,
        headers=Utils().common_headers_json(),
        payload={"firstname" : "Nitha"},
        in_json=False)
        verify_http_status_code(response, expected_data=500)
