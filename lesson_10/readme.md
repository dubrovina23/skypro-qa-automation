# Домашнее задание №10 — Page Object и Allure

Два UI-теста проверяют отложенное сложение в калькуляторе и оформление
заказа в магазине Sauce Demo.

## Подготовка на Windows

1. Установите Python, Chrome и Firefox. Для тестов нужен доступ к учебным
   сайтам. При первом запуске Selenium может скачать драйверы браузеров.
2. Установите Java 8 или новее и укажите папку установки в пользовательской
   переменной `JAVA_HOME`.
3. Скачайте ZIP-архив Allure Report 2 по ссылке из
   [инструкции для Windows](https://allurereport.org/docs/v2/install-for-windows/).
   Распакуйте его в пользовательскую папку вне репозитория и добавьте
   подпапку `bin` в пользовательскую переменную `Path`.
4. Откройте новый PowerShell и убедитесь, что доступны команды
   `java -version` и `allure --version`.

## Проверка стиля и запуск тестов

Выполните из корня репозитория.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r lesson_10\requirements.txt
.\.venv\Scripts\python.exe -m flake8 lesson_10
.\.venv\Scripts\python.exe -m pytest -v lesson_10 --alluredir=lesson_10\allure-results --clean-alluredir
```

Pytest записывает результаты в `lesson_10/allure-results`. Параметр
`--clean-alluredir` очищает эту папку перед новым запуском.

## Просмотр отчёта

Чтобы открыть временный отчёт в браузере, выполните:

```powershell
allure serve lesson_10\allure-results
```

Чтобы сохранить отчёт и открыть его позже, выполните:

```powershell
allure generate lesson_10\allure-results -o lesson_10\allure-report --clean
allure open lesson_10\allure-report
```

В отчёте видны названия, описания, шаги и результаты проверок.
Папки с результатами и отчётом исключены из Git.
