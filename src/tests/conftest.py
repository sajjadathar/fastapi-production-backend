from src.db.main import get_session
from src import app

from unittest.mock import Mock

mock_session = Mock()

def get_mock_session():
    yield mock_session


app.dependency_overrides[get_session] = get_mock_session
