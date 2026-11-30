
from getpass import getpass

import pytest
from sqlalchemy import create_engine
from sqlalchemy.engine import URL


@pytest.fixture(scope="session")
def db_engine():
    password = getpass("Password for skypro_test: ")

    url = URL.create(
        "postgresql+psycopg2",
        username="skypro_test",
        password=password,
        host="localhost",
        port=5432,
        database="postgres",
    )

    engine = create_engine(url)

    try:
        yield engine
    finally:
        engine.dispose()
