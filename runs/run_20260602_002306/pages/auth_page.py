from playwright.sync_api import Page, Locator
import time # For wait_for_timeout

class AuthPage:
    def __init__(self, page: Page):
        self.page = page
        # Shared navigation elements (subset for auth pages)
        self.nav_home_link: Locator = page.locator("[data-test='nav-home']")
        self.nav_sign_in_link: Locator = page.locator("[data-test='nav-sign-in']")
        
        # Login page elements
        self.login_form: Locator = page.locator("[data-test='login-form']")
        self.login_email_input: Locator = page.locator("[data-test='email']")
        self.login_password_input: Locator = page.locator("[data-test='password']")
        self.login_submit_button: Locator = page.locator("[data-test='login-submit']")
        self.register_link: Locator = page.locator("[data-test='register-link']")
        self.forgot_password_link: Locator = page.locator("[data-test='forgot-password-link']")

        # Registration page elements
        self.register_form: Locator = page.locator("[data-test='register-form']")
        self.register_first_name_input: Locator = page.locator("[data-test='first-name']")
        self.register_last_name_input: Locator = page.locator("[data-test='last-name']")
        self.register_dob_input: Locator = page.locator("[data-test='dob']")
        self.register_country_select: Locator = page.locator("[data-test='country']")
        self.register_postal_code_input: Locator = page.locator("[data-test='postal_code']")
        self.register_house_number_input: Locator = page.locator("[data-test='house_number']")
        self.register_street_input: Locator = page.locator("[data-test='street']")
        self.register_city_input: Locator = page.locator("[data-test='city']")
        self.register_state_input: Locator = page.locator("[data-test='state']")
        self.register_phone_input: Locator = page.locator("[data-test='phone']")
        self.register_email_input: Locator = page.locator("[data-test='email']") # Note: same test_id as login email
        self.register_password_input: Locator = page.locator("[data-test='password']") # Note: same test_id as login password
        self.register_submit_button: Locator = page.locator("[data-test='register-submit']")

        # Generic error message locator (assuming a common pattern)
        self.error_message: Locator = page.locator(".alert.alert-danger") # Common Bootstrap alert for errors

    def navigate_to_login(self, base_url: str) -> None:
        """Navigates to the login page."""
        self.page.goto(f"{base_url}/auth/login")
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle

    def navigate_to_register(self, base_url: str) -> None:
        """Navigates to the registration page."""
        self.page.goto(f"{base_url}/auth/register")
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle

    def login(self, email: str, password: str) -> None:
        """Performs a user login."""
        self.login_email_input.fill(email)
        self.login_password_input.fill(password)
        self.login_submit_button.click()
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle

    def register(self, first_name: str, last_name: str, dob: str, country_index: int,
                 postal_code: str, house_number: str, street: str, city: str, state: str,
                 phone: str, email: str, password: str) -> None:
        """Performs user registration."""
        self.register_first_name_input.fill(first_name)
        self.register_last_name_input.fill(last_name)
        self.register_dob_input.fill(dob)
        self.register_country_select.select_option(index=country_index) # CRITICAL COUNTRY SELECT RULE
        self.register_postal_code_input.fill(postal_code)
        self.register_house_number_input.fill(house_number)
        self.register_street_input.fill(street)
        self.register_city_input.fill(city)
        self.register_state_input.fill(state)
        self.register_phone_input.fill(phone)
        self.register_email_input.fill(email)
        self.register_password_input.fill(password)
        self.register_submit_button.click()
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle
