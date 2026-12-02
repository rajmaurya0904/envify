"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import envify


def test_version_is_set() -> None:
    assert envify.__version__
