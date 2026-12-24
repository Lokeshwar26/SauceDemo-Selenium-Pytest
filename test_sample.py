def test_login_status(fresh_browser):
    status_code = 401
    assert status_code == 200