import pytest
import allure
from src.modules.wrapper.api_request_wrapper import *
from src.endpoints.api_constants import API_constants
from src.utils.utils import Utils
from src.modules.payload_manager.payload_manager import *
from src.modules.verification.common_verification import *
import logging


@pytest.fixture(scope="session")
def create_token():
    LOGGER = logging.getLogger(__name__)
    LOGGER.info(" Test Started...")
    response = post_request(url=API_constants().create_token_url(),
                            auth=None,
                            headers=Utils().common_headers_json(),
                            payload=payload_create_token(),
                            in_json=False)
    verify_http_status_code(response, expected_data=200)
    verify_json_data_for_not_null(response.json()["token"])
    return response.json()["token"]

@pytest.fixture(scope="session")
def create_booking_id():
    LOGGER = logging.getLogger(__name__)
    LOGGER.info(" Test Started...")
    response = post_request(url=API_constants().create_booking_url(),
                            auth=None,
                            headers=Utils().common_headers_json(),
                            payload=payload_create_booking(),
                            in_json=False)
    verify_http_status_code(response, expected_data=200)
    verify_json_key_for_not_null(response.json()["bookingid"])
    return response.json()["bookingid"]