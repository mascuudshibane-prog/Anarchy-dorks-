import inspect

from anarchy_dorks import LegacyClient, LegacySubClient


def test_legacy_login_signature_accepts_identifier_and_password():
    params = inspect.signature(LegacyClient.login).parameters
    assert list(params)[:3] == ["self", "identifier", "password"]
    assert "sid" not in params


def test_legacy_subclient_accepts_community_id():
    params = inspect.signature(LegacySubClient.__init__).parameters
    assert "comId" in params
    assert "client" not in params
