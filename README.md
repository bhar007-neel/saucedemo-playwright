# SauceDemo Playwright Test Suite

End-to-end UI test automation for [saucedemo.com](https://www.saucedemo.com) using **Playwright + pytest** in Python.

Covers login flows (valid, invalid password, locked-out user) and add-to-cart flows (badge count, cart contents, multiple items), with automatic **screenshot capture on failure** and **Playwright trace retention** for debugging.

## Project structure

```
├── pages/                  # Page Object Model — selectors & actions per page
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/
│   ├── test_login.py       # 3 login scenarios
│   └── test_cart.py        # 3 cart scenarios
├── conftest.py             # fixtures + screenshot-on-failure hook
├── pytest.ini              # browser config, trace retention
└── .github/workflows/ci.yml  # CI: runs suite on every push
```

## Design decisions

- **Page Object Model** — selectors live in one place per page, so tests read like user stories and a UI change means editing one file, not every test.
- **Screenshot on failure** — a `pytest_runtest_makereport` hook exposes each test's outcome to an autouse fixture, which saves a full-page PNG to `screenshots/` only when a test fails. CI uploads these as artifacts.
- **Trace retention** — `--tracing retain-on-failure` keeps a full Playwright trace (DOM snapshots, network, console) for failed tests. Open with `playwright show-trace test-results/<...>/trace.zip`.
- **Web-first assertions** — `expect()` auto-waits and retries, avoiding flaky `sleep()` calls.

## Run locally

```bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest -v                 # headless
pytest -v --headed        # watch the browser
```

## CI

GitHub Actions runs the full suite on every push/PR to `main`. On failure, screenshots and traces are uploaded as build artifacts.

> Note: SauceDemo credentials (`standard_user` / `secret_sauce`) are public demo credentials published by Sauce Labs — not secrets.
