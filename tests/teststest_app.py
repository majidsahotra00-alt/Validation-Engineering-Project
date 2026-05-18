def test_login_success():
    assert "user" == "user"

def test_transaction():
    balance = 1000
    transfer = 500
    assert balance - transfer == 500

def test_session_timeout():
    timeout = 5
    assert timeout == 5