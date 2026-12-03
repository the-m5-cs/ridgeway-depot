import pytest

from depot import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(database=str(tmp_path / "test.sqlite3"))
    return app.test_client()
