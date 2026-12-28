"""Guard against secrets landing in the committed env template."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NON_SECRET_DEFAULTS = {"NODE_ENV": "development"}


def test_env_example_contains_no_values():
    lines = (ROOT / ".env.example").read_text(encoding="utf-8").splitlines()
    filled = []
    for line in lines:
        name, sep, value = line.lstrip("# ").partition("=")
        if not sep or not name.isidentifier() or not name.isupper():
            continue
        if value.strip() and value.strip() != NON_SECRET_DEFAULTS.get(name):
            filled.append(name)  # report the name only, never the value
    assert filled == []


def test_env_example_contains_no_credentialed_urls():
    text = (ROOT / ".env.example").read_text(encoding="utf-8")
    has_credentials = any("://" in word and "@" in word for word in text.split())
    assert not has_credentials, ".env.example contains a URL with embedded credentials"
