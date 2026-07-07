"""Shared fixtures and hooks.

Key feature: automatic screenshot capture on test failure.
Screenshots land in ./screenshots/<test_name>.png so CI can upload
them as artifacts for debugging.
"""

from pathlib import Path

import pytest

SCREENSHOT_DIR = Path(__file__).parent / "screenshots"

VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"


@pytest.fixture
def credentials() -> dict:
    """Valid SauceDemo credentials (public demo site, not secrets)."""
    return {"username": VALID_USER, "password": VALID_PASSWORD}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach the test result to the item so fixtures/teardown can see it."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page):
    """After each test, save a full-page screenshot if the test failed."""
    yield
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call is not None and rep_call.failed:
        SCREENSHOT_DIR.mkdir(exist_ok=True)
        path = SCREENSHOT_DIR / f"{request.node.name}.png"
        page.screenshot(path=str(path), full_page=True)
        print(f"\n[screenshot saved] {path}")
