
from uuid import uuid4

from sqlalchemy import text


def test_add_subject(db_engine) -> None:
    title = f"QA_Lesson9_{uuid4().hex}"

    try:
        # Добавляем новый предмет
        with db_engine.begin() as connection:
            connection.execute(
                text(
                    "INSERT INTO public.subject (subject_title) "
                    "VALUES (:title)"
                ),
                {"title": title},
            )

        # Проверяем, что предмет появился в БД
        with db_engine.connect() as connection:
            result = connection.execute(
                text(
                    "SELECT COUNT(*) FROM public.subject "
                    "WHERE subject_title = :title"
                ),
                {"title": title},
            )
            count = result.scalar_one()

        assert count == 1

    finally:
        # Удаляем созданный предмет
        with db_engine.begin() as connection:
            connection.execute(
                text(
                    "DELETE FROM public.subject "
                    "WHERE subject_title = :title"
                ),
                {"title": title},
            )


def test_update_subject(db_engine) -> None:
    original_title = f"QA_Lesson9_update_{uuid4().hex}"
    updated_title = f"{original_title}_changed"

    try:
        # Создаём тестовый предмет и изменяем его
        with db_engine.begin() as connection:
            connection.execute(
                text(
                    "INSERT INTO public.subject (subject_title) "
                    "VALUES (:title)"
                ),
                {"title": original_title},
            )

            result = connection.execute(
                text(
                    "UPDATE public.subject "
                    "SET subject_title = :new_title "
                    "WHERE subject_title = :old_title"
                ),
                {
                    "new_title": updated_title,
                    "old_title": original_title,
                },
            )

            assert result.rowcount == 1

        # Проверяем сохранённое изменение
        with db_engine.connect() as connection:
            result = connection.execute(
                text(
                    "SELECT subject_title FROM public.subject "
                    "WHERE subject_title = :title"
                ),
                {"title": updated_title},
            )
            titles = result.scalars().all()

        assert titles == [updated_title]

    finally:
        # Удаляем только собственные тестовые данные
        with db_engine.begin() as connection:
            connection.execute(
                text(
                    "DELETE FROM public.subject "
                    "WHERE subject_title IN (:old_title, :new_title)"
                ),
                {
                    "old_title": original_title,
                    "new_title": updated_title,
                },
            )


def test_delete_subject(db_engine) -> None:
    title = f"QA_Lesson9_delete_{uuid4().hex}"

    try:
        # Создаём тестовый предмет
        with db_engine.begin() as connection:
            connection.execute(
                text(
                    "INSERT INTO public.subject (subject_title) "
                    "VALUES (:title)"
                ),
                {"title": title},
            )

        # Проверяем, что предмет существует
        with db_engine.connect() as connection:
            count_before = connection.execute(
                text(
                    "SELECT COUNT(*) FROM public.subject "
                    "WHERE subject_title = :title"
                ),
                {"title": title},
            ).scalar_one()

        assert count_before == 1

        # Удаляем созданный предмет
        with db_engine.begin() as connection:
            result = connection.execute(
                text(
                    "DELETE FROM public.subject "
                    "WHERE subject_title = :title"
                ),
                {"title": title},
            )
            deleted_count = result.rowcount

        assert deleted_count == 1

        # Проверяем отсутствие предмета после удаления
        with db_engine.connect() as connection:
            count_after = connection.execute(
                text(
                    "SELECT COUNT(*) FROM public.subject "
                    "WHERE subject_title = :title"
                ),
                {"title": title},
            ).scalar_one()

        assert count_after == 0

    finally:
        # Дополнительная очистка при ошибке теста
        with db_engine.begin() as connection:
            connection.execute(
                text(
                    "DELETE FROM public.subject "
                    "WHERE subject_title = :title"
                ),
                {"title": title},
            )
