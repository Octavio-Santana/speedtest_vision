import pytest
from fastapi.testclient import TestClient

from speedtest_vision.app import app


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def files():
    return {
        'file': (
            'speedtest_01.png',
            open('data/speedtest_01.png', 'rb'),
            'image/png',
        )
    }
