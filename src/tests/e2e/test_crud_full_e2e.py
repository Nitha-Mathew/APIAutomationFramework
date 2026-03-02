from src.endpoints.api_constants import API_constants
from src.modules.wrapper.api_request_wrapper import *
from src.utils.utils import *
from src.modules.payload_manager.payload_manager import *
from src.modules.verification.common_verification import *

class TestCRUDBooking(object):

    def test_update_booking_id_token(self,create_token,create_booking_id):
        self.create_token=create_token
        self.booking_id=create_booking_id
        put_url=API_constants().patch_put_delete_url(booking_id=self.booking_id)
        response=put_request(url=put_url,
                             auth=None,#we write authentication(token in header
                             headers=Utils().common_headers_put_patch_delete_basic_cookie(token=self.create_token),
                             payload=payload_update_booking(),
                             in_json=False)
        print(response.json())
        verify_http_status_code(response_data=response.status_code,expected_data=200)
        verify_response_key(key=response.json()["firstname"],expected_data="Amit")
        verify_response_key(key=response.json()["lastname"],expected_data="Brown")

    def test_delete_booking_id(self,create_token,create_booking_id):
        delete_url = API_constants().patch_put_delete_url(create_booking_id)
        delete_response_data = delete_request(url=delete_url,
                                              auth=None,  # we write authentication(token in header
                                              headers=Utils().common_headers_put_patch_delete_basic_cookie(
                                                  token=create_token),
                                              in_json=False)
        print(delete_response_data.json())
        verify_response_delete(response=delete_response_data.text)
        verify_http_status_code(response_data=delete_response_data.status_code, expected_data=201)





