class LoginPage(BasePage):
    LOGIN_LINK = (By.XPATH, "//a[normalize-space()='Login']")
    USERNAME_INPUT = (By.XPATH, "//input[@placeholder='Please enter your Phone or Email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Please enter your password']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='LOGIN']")
    FORGOT_PASSWORD = (By.XPATH, "//div[text()='Forgot password?']")
    SIGNUP_LINK = (By.XPATH, "//span[text()='Sign up']")
    GOOGLE_LOGIN = (By.XPATH, "//span[normalize-space()='Google']")


    def __init__(self, driver):
        super().__init__(driver)

    def click_login_link(self):
        self.click_element(self.LOGIN_LINK)

    def enter_username(self, username):
        self.enter_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.enter_text(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        self.click_element(self.LOGIN_BUTTON)

    def click_forgot_password(self):
        self.click_element(self.FORGOT_PASSWORD)

    def click_signup_link(self):
        self.click_element(self.SIGNUP_LINK)


    def click_google_login(self):
         self.click_element(self.GOOGLE_LOGIN)

    def login(self, username, password):
        self.click_login_link()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()