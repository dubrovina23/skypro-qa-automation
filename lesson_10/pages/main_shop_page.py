from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainShopPage:
    PRODUCT_BUTTONS = {
        "Sauce Labs Backpack": (
            By.CSS_SELECTOR,
            "[data-test='add-to-cart-sauce-labs-backpack']"
        ),
        "Sauce Labs Bolt T-Shirt": (
            By.CSS_SELECTOR,
            "[data-test='add-to-cart-sauce-labs-bolt-t-shirt']"
        ),
        "Sauce Labs Onesie": (
            By.CSS_SELECTOR,
            "[data-test='add-to-cart-sauce-labs-onesie']"
        ),
    }

    CART_LINK = (
        By.CSS_SELECTOR,
        "[data-test='shopping-cart-link']"
    )

    def __init__(self, driver: WebDriver) -> None:
        """Сохраняет драйвер и настраивает ожидание.

        driver (WebDriver) — драйвер открытого браузера.
        Возвращает None.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def add_product(self, product_name: str) -> None:
        """Добавляет товар в корзину.

        product_name (str) — название товара из каталога.
        Возвращает None.
        """
        locator = self.PRODUCT_BUTTONS[product_name]
        button = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        button.click()

    def open_cart(self) -> None:
        """Открывает корзину. Возвращает None."""
        self.wait.until(
            EC.element_to_be_clickable(self.CART_LINK)
        ).click()
