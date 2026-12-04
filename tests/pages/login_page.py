from playwright.sync_api import Page, Locator


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.screen: Locator = page.get_by_test_id("login-screen")
        self.email_input: Locator = page.get_by_test_id("login-email")
        self.password_input: Locator = page.get_by_test_id("login-password")
        self.submit_button: Locator = page.get_by_test_id("login-submit")
        self.error_message: Locator = page.get_by_test_id("login-error")

    def goto(self) -> None:
        self.page.goto("/")

    def login(self, email: str, password: str) -> None:
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_button.click()
