import allure
from selenium import webdriver

from lesson_10.pages.cart_page import CartPage
from lesson_10.pages.checkout_page import CheckoutPage
from lesson_10.pages.login_page import LoginPage
from lesson_10.pages.main_shop_page import MainShopPage


@allure.title("Оформление заказа из трёх товаров")
@allure.description("Проверяет состав корзины и итоговую стоимость заказа.")
@allure.feature("Оформление заказа")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop_checkout_page_object() -> None:
    driver = webdriver.Firefox()

    try:
        login_page = LoginPage(driver)
        main_page = MainShopPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)
        products = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie",
        ]

        with allure.step("Войти в учебный магазин"):
            login_page.open()
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить три товара и открыть корзину"):
            for product in products:
                main_page.add_product(product)
            main_page.open_cart()

        with allure.step("Проверить состав корзины"):
            assert sorted(cart_page.get_product_names()) == sorted(products)

        with allure.step("Заполнить данные покупателя и открыть сводку"):
            cart_page.checkout()
            checkout_page.fill_customer_data(
                "Екатерина", "Тестовая", "123456"
            )
            checkout_page.continue_checkout()

        with allure.step("Проверить итоговую стоимость $58.29"):
            total_text = checkout_page.get_total()
            assert total_text == "Total: $58.29", (
                f"Ожидалось $58.29, получено: {total_text}"
            )
    finally:
        driver.quit()
