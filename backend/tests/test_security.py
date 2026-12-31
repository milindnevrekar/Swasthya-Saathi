from app.security import hash_password, verify_password


def test_password_hash_is_not_plaintext_and_verifies():
    raw = "a-long-test-password-123"
    hashed = hash_password(raw)
    assert hashed != raw
    assert verify_password(raw, hashed)
    assert not verify_password("wrong-password", hashed)
