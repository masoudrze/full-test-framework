import pytest
from uuid import uuid4
from core.data_generator import generate_national_code
from core.api_client import APIClient
from core.config import settings


def create_api_client():
    client = APIClient(
        base_url=settings.api_base_url,
        timeout=settings.request_timeout,
    )

    client.set_headers({
        "Accept": "application/json; version=v1",
        "Content-Type": "application/json",
        "accept-language": "fa",
    })

    return client


def authenticate(client, username, password):

    login_response = client.post(
        "/RMS/v1/login",
        json={
            "username": username,
            "password": password,
        },
    )

    assert login_response.status_code == 200, login_response.text
    assert login_response.json()["Success"] is True

    otp_response = client.post(
        "/RMS/v1/verify_otp",
        json={
            "username": username,
            "otp_string": settings.otp,
        },
    )

    assert otp_response.status_code == 200, otp_response.text
    assert otp_response.json()["Success"] is True

    access_token = otp_response.json()["Data"]["access_token"]

    assert access_token

    client.set_headers({
        "Authorization": f"Bearer {access_token}"
    })

    return client


@pytest.fixture
def api_client():

    client = create_api_client()

    try:
        yield client
    finally:
        client.close()


@pytest.fixture(scope="session")
def authenticated_client():

    client = create_api_client()

    try:
        authenticate(
            client,
            settings.username,
            settings.password
        )

        yield client
    finally:
        client.close()




#------------------------------------------------------------------------

# @pytest.fixture(scope="session")
# def api_client():

#     client = APIClient(
#         base_url=settings.api_base_url,
#         timeout=settings.request_timeout,
#     )

#     client.set_headers({
#         "Accept": "application/json; version=v1",
#         "Content-Type": "application/json",
#         "accept-language": "fa",
#     })

#     yield client

#     client.close()


# @pytest.fixture(scope="session")
# def authenticated_client(api_client):

#     login_response = api_client.post(
#         "/RMS/v1/login",
#         json={
#             "username": settings.username,
#             "password": settings.password,
#         },
#     )

#     assert login_response.status_code == 200
#     assert login_response.json()["Success"] is True

#     otp_response = api_client.post(
#         "/RMS/v1/verify_otp",
#         json={
#             "username": settings.username,
#             "otp_string": settings.otp,
#         },
#     )

#     assert otp_response.status_code == 200
#     assert otp_response.json()["Success"] is True

#     access_token = otp_response.json()["Data"]["access_token"]

#     assert access_token

#     api_client.set_headers({
#         "Authorization": f"Bearer {access_token}"
#     })

#     return api_client





@pytest.fixture
def defined_role(authenticated_client):

    title = f"QA-Role-{uuid4().hex[:8]}"

    response = authenticated_client.post(
        "/RMS/v1/roles",
        json={"title": title},
    )

    assert response.status_code == 201, response.text


    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]



@pytest.fixture
def role_with_permissions(authenticated_client, defined_role):

    role_id = defined_role["role_id"]
    permission_ids = [5,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46]

    response = authenticated_client.patch(
        f"/RMS/v1/roles/{role_id}/access",
        json={"permission_ids": permission_ids}
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True

    return defined_role



@pytest.fixture
def defined_user(authenticated_client, defined_role):

    payload = {
        "first_name": "QA",
        "last_name": "Test",
        "national_code": generate_national_code(),
        "mobile": "09127712038",
        "user_name": f"qa_{uuid4().hex[:8]}",
        "password": "Test@123456",
        "role_ids": [defined_role["role_id"]]
    }

    response = authenticated_client.post(
        "/RMS/v1/users",
        json=payload
    )

    assert response.status_code == 201, response.text
    assert response.json()["Success"] is True

    return {
        **response.json()["Data"],
        "user_name": payload["user_name"],
        "password": payload["password"]
    }



@pytest.fixture
def authenticate_defined_user(api_client, defined_user):

    return authenticate(
        api_client,
        defined_user["user_name"],
        defined_user["password"]
    )



@pytest.fixture
def ready_user_client(authenticate_defined_user, defined_user):

    new_password = "Aa123456"

    response = authenticate_defined_user.post(
        "/RMS/v1/change_password",
        json={
            "old_password": defined_user["password"],
            "new_password": new_password,
            "confirm_new_password": new_password
        }
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True

    return authenticate_defined_user
# @pytest.fixture
# def defined_user(authenticated_client,defined_role):
#     role_ids = defined_role["role_id"]
#     payload = {
#         "first_name": "QA",
#         "last_name": "Test",
#         "national_code": generate_national_code(),
#         "mobile": "09127712038",
#         "user_name": f"qa_{uuid4().hex[:8]}",
#         "password": "Test@123456",
#         "role_ids": role_ids
#     }

#     response = authenticated_client.post(
#         "/RMS/v1/users",
#         json=payload
#     )

#     assert response.status_code == 201, response.text
#     assert response.json()["Success"] is True

#     return response.json()["Data"]


# @pytest.fixture
# def defined_user(authenticated_client, defined_role):
#     payload = {
#         "first_name": "QA",
#         "last_name": "Test",
#         "national_code": generate_national_code(),
#         "mobile": "09127712038",
#         "user_name": f"qa_{uuid4().hex[:8]}",
#         "password": "Test@123456",
#         "role_ids": [defined_role["role_id"]]
#     }

#     response = authenticated_client.post(
#         "/RMS/v1/users",
#         json=payload
#     )

#     assert response.status_code == 201, response.text
#     assert response.json()["Success"] is True

#     return response.json()["Data"]
       
    


# @pytest.fixture
# def authenticate_defined_user(defined_user):

#     client = APIClient(
#         base_url=settings.api_base_url,
#         timeout=settings.request_timeout
#     )

#     client.set_headers({
#         "Accept": "application/json; version=v1",
#         "Content-Type": "application/json",
#         "accept-language": "fa"
#     })

#     try:
#         username = defined_user["user_name"]
#         password = defined_user["password"]

#         login_response = client.post(
#             "/RMS/v1/login",
#             json={
#                 "username": username,
#                 "password": password
#             }
#         )

#         assert login_response.status_code == 200, login_response.text
#         assert login_response.json()["Success"] is True

#         otp_response = client.post(
#             "/RMS/v1/verify_otp",
#             json={
#                 "username": username,
#                 "otp_string": settings.otp
#             }
#         )

#         assert otp_response.status_code == 200, otp_response.text
#         assert otp_response.json()["Success"] is True

#         access_token = otp_response.json()["Data"]["access_token"]

#         assert access_token

#         client.set_headers({
#             "Authorization": f"Bearer {access_token}"
#         })

#         yield client

#     finally:
#         client.close()




# @pytest.fixture
# def ready_user_client(authenticate_defined_user, defined_user):

#     new_password = "Aa123456"

#     payload = {
#         "old_password": defined_user["password"],
#         "new_password": new_password,
#         "confirm_new_password": new_password
#     }

#     response = authenticate_defined_user.post(
#         "/RMS/v1/change_password",
#         json=payload
#     )

#     assert response.status_code == 200, response.text
#     assert response.json()["Success"] is True

#     return authenticate_defined_user





@pytest.fixture
def defined_data_source(authenticated_client):
    data_source_title = f"QA-Role-{uuid4().hex[:8]}"
    ip = "192.168.1.1"
    port = "1234"
    user_name = "user"
    password = "password"
    service_name = "service_name"


    response = authenticated_client.post(
        "/RMS/v1/data_source",
        json={
                "data_source_title": data_source_title,
                "ip": ip,
                "port": port,
                "user_name": user_name,
                "password": password,
                "service_name": service_name
        },

    )

    assert response.status_code == 201, response.text


    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]



@pytest.fixture
def defined_report_category(authenticated_client):

    report_category_title = f"QA-Report-Category-{uuid4().hex[:8]}"
    parent_category_id = None

    response = authenticated_client.post(
        "/RMS/v1/report_categories",
        json={"report_category_title": report_category_title,
              "parent_category_id": parent_category_id
              },
    )

    assert response.status_code == 201, response.text


    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]





#////////////////////////////////////////////////////


@pytest.fixture(scope="session")
def authenticate_defined_user(api_client,defined_user):
    username = defined_user["user_name"]
    password = "Test@123456"
    login_response = api_client.post(
        "/RMS/v1/login",
        json={
            "username": username,
            "password": password,
        },
    )

    assert login_response.status_code == 200
    assert login_response.json()["Success"] is True

    otp_response = api_client.post(
        "/RMS/v1/verify_otp",
        json={
            "username": settings.username,
            "otp_string": settings.otp,
        },
    )

    assert otp_response.status_code == 200
    assert otp_response.json()["Success"] is True

    access_token = otp_response.json()["Data"]["access_token"]

    assert access_token

    api_client.set_headers({
        "Authorization": f"Bearer {access_token}"
    })

    return api_client


@pytest.fixture(scope="session")
def test_change_password(authenticate_defined_user):

    new_password = "Aa123456"

    payload = {
        "old_password": "Test@123456",
        "new_password": new_password,
        "confirm_new_password": new_password
    }

    response = authenticate_defined_user.post(
        "/RMS/v1/change_password",
        json=payload
    )

    assert response.status_code == 200, response.text

   