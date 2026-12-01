import allure
from selenium import webdriver

from lesson_10.pages.calculator_page import CalculatorPage


@allure.title("Сложение в калькуляторе с задержкой")
@allure.description("Проверяет сложение 7 и 8 при задержке 45 секунд.")
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_slow_calculator_page_object() -> None:
    driver = webdriver.Chrome()

    try:
        calculator = CalculatorPage(driver)

        with allure.step("Открыть калькулятор и задать задержку 45 секунд"):
            calculator.open()
            calculator.set_delay(45)

        with allure.step("Ввести выражение 7 + 8 и нажать ="):
            calculator.press_button("7")
            calculator.press_button("+")
            calculator.press_button("8")
            calculator.press_button("=")

        with allure.step("Проверить, что на экране появилось число 15"):
            assert calculator.get_result("15") == "15"
    finally:
        driver.quit()
