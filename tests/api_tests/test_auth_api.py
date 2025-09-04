import pytest


@pytest.mark.api
def test_reqres_login_success(auth_api, test_data):
    creds = test_data["reqres_login"]
    resp = auth_api.login(creds["email"], creds["password"])
    assert resp.status_code == 200
    data = resp.json()
    assert "token" in data