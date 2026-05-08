import pytest

from config import Config


def test_runtime_validation_requires_core_secrets(monkeypatch):
    monkeypatch.delenv("BOT_TOKEN", raising=False)
    monkeypatch.delenv("ADMIN_IDS", raising=False)
    monkeypatch.delenv("TG_PAY_TOKEN", raising=False)

    cfg = Config()

    with pytest.raises(RuntimeError) as exc:
        cfg.validate_runtime()

    message = str(exc.value)
    assert "BOT_TOKEN" in message
    assert "ADMIN_IDS" in message
    assert "TG_PAY_TOKEN" in message


def test_support_username_accepts_at_prefix(monkeypatch):
    monkeypatch.setenv("SUPPORT_USERNAME", "@support_user")

    assert Config().SUPPORT_USERNAME == "support_user"
