from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ForgotPage:
    def __init__(self, driver):
        self.driver = driver
        self.email = (By.NAME, "email")
        self.reset_btn = (By.XPATH, "//button[text()='Reset Password']")

    def enter_email(self, email):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.email)).send_keys(email)

    def click_reset(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.reset_btn)).click()
