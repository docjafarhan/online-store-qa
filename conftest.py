"""Starts the app once on a free port and resets its data before every test."""
import threading

import pytest
from werkzeug.serving import make_server

import app as portal


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, portal.app, threaded=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(autouse=True)
def clean_data():
    portal.reset()


@pytest.fixture
def store(page):
    from store_page import StorePage
    return StorePage(page).open()
