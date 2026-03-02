#assertions

def verify_http_status_code(response_data, expected_data):
    assert response_data.status_code==expected_data, "Failed to match the status code"

def verify_response_key(key, expected_data):
    assert key == expected_data

def verify_json_key_for_not_null(key):
    assert key !=0,"Failed - key is non empty" +key
    assert  key>0, "Failed - key is greater than zero"

def verify_json_data_for_not_null(data):
    assert data !=None #"Failed - data is non empty" +data
    #assert data =="", "Failed - data is empty"

def verify_response_delete(response):
    assert "Created" in response