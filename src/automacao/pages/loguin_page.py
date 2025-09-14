from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def fazer_login(self, username, password):
        username_field = self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))
        password_field = self.wait.until(EC.visibility_of_all_elements_located(self.PASSWORD_INPUT))
        login_button_element = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))

        username_field.clear()
        username_field.send_keys(username)

        password_field.clear()
        password_field.send_keys(password)

        login_button_element.click()