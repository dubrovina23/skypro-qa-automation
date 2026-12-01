from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver: WebDriver) -> None:
        """Сохраняет драйвер и настраивает ожидание.

        driver (WebDriver) — драйвер открытого браузера.
        Возвращает None.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self) -> None:
        """Открывает страницу входа. Возвращает None."""
        self.driver.get(self.URL)

    def login(self, username: str, password: str) -> None:
        """Вводит учётные данные и отправляет форму входа.

        username (str) — имя пользователя.
        password (str) — пароль.
        Возвращает None.
        """
        username_field = self.wait.until(
            EC.visibility_of_element_located(self.USERNAME)
        )
        username_field.send_keys(username)

        password_field = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        )
        password_field.send_keys(password)

        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).click()
