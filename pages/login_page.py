from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email = page.locator("input[placeholder='Enter your email address']")
        self.password = page.locator("input[placeholder='Input your password']")
        self.login_button = page.locator("button:has-text('Sign in')")

    def login(self, email: str, password: str):
        self.email.fill(email)
        self.password.fill(password)
        self.login_button.click()
