
from sqlalchemy import text


def test_db_connection(db_engine) -> None:
    with db_engine.connect() as connection:
        username = connection.execute(
            text("SELECT current_user")
        ).scalar_one()

        subject_count = connection.execute(
            text("SELECT COUNT(*) FROM public.subject")
        ).scalar_one()

    assert username == "skypro_test"
    assert subject_count >= 0
