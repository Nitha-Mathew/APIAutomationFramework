from src.modules.wrapper.api_request_wrapper import *
from src.endpoints.api_constants import *
from src.modules.verification.common_verification import *
from src.utils.utils import Utils


class TestGetBooking:
    def test_verify_existing_bookingid(self):
        booking_id = 1
        response=get_request(url=API_constants().patch_put_delete_url(booking_id=booking_id), auth=None)
        verify_http_status_code(response, expected_data=200)
        print(response.json()["firstname"])
        verify_json_data_for_not_null(response.json()["firstname"])

    def test_verify_invalid_booking_not_exist(self):
        invalid_booking_id = 999999
        response = get_request(
            url=API_constants().patch_put_delete_url(invalid_booking_id),
            auth=None
        )
        verify_http_status_code(response_data=response.status_code, expected_data=404)






