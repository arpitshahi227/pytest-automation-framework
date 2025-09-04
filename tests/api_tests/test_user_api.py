def test_get_user_api(config):
    from api.user_api import UserAPI
    user_api = UserAPI(config.get_api_url())
    res = user_api.get_user(2)
    assert res.status_code == 200
    assert res.json()["data"]["id"] == 2
