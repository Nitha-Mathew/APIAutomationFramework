import pytest
import allure
from src.modules.wrapper.api_request_wrapper import put_request, post_request
from src.endpoints.api_constants import API_constants
from src.utils.utils import Utils
from src.modules.payload_manager.payload_manager import *
from src.modules.verification.common_verification import *


class TestPutBooking:

    def test_verify_existing_booking_update_put(self):
        # Step 1: Generate token
        token_response = post_request(
            url=API_constants().create_token_url(),
            auth=None,
            headers=Utils().common_headers_json(),
            payload=payload_create_token(),
            in_json=False
        )
        token = token_response.json()["token"]

        # Step 2: Create a booking to update
        create_response = post_request(
            url=API_constants().create_booking_url(),
            auth=None,
            headers=Utils().common_headers_json(),
            payload=payload_create_booking(),
            in_json=False
        )
        booking_id = create_response.json()["booking_id"]

        # Step 3: Update the booking using PUT
        response = put_request(
            url=API_constants().patch_put_delete_url(booking_id),
            headers=Utils().common_headers_put_patch_delete_basic_cookie(token),
            payload=payload_update_booking(),
            in_json=False
        )

        # Step 4: Assertions
        verify_http_status_code(response_data=response.status_code, expected_data=200)