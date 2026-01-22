from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # Locators
        self.username = (By.NAME, "username")
        self.password = (By.NAME, "password")
        self.login_button = (By.TAG_NAME, "button")
        self.forgot_link = (By.LINK_TEXT, "Forgot Password?")

    def login(self, user, pwd):
        self.wait.until(EC.visibility_of_element_located(self.username)).clear()
        self.driver.find_element(*self.username).send_keys(user)

        self.driver.find_element(*self.password).clear()
        self.driver.find_element(*self.password).send_keys(pwd)

        self.driver.find_element(*self.login_button).click()

    def click_forgot_password(self):
        self.wait.until(EC.element_to_be_clickable(self.forgot_link)).click()
