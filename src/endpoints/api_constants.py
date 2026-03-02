#contains endpoints

class API_constants:
    def base_url(self):
        url="https://restful-booker.herokuapp.com"
        return url

    def create_booking_url(self):
        url="https://restful-booker.herokuapp.com/booking"
        return url

    def create_token_url(self):
        url="https://restful-booker.herokuapp.com/auth"
        return url

    def patch_put_delete_url(self,booking_id):
        url="https://restful-booker.herokuapp.com/booking/" + str(booking_id)
        return url
