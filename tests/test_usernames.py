from auth.usernames import normalize_username


def test_normalize_username():
    assert normalize_username("  Ada ") == "ada"
    assert normalize_username("ada") == "ada"
    assert normalize_username("Ada Lovelace") == "ada lovelace"
