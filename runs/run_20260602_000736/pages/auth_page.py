from playwright.sync_api import Page
import time

class AuthPage:
    def __init__(self, page: Page):
        self.page = page

        # Navigation elements (common to many pages)
        self.nav_home_link = page.locator("[data-test='nav-home']")
        self.nav_categories_button = page.locator("[data-test='nav-categories']")
        self.nav_hand_tools_link = page.locator("[data-test='nav-hand-tools']")
        self.nav_power_tools_link = page.locator("[data-test='nav-power-tools']")
        self.nav_other_link = page.locator("[data-test='nav-other']")
        self.nav_special_tools_link = page.locator("[data-test='nav-special-tools']")
        self.nav_rentals_link = page.locator("[data-test='nav-rentals']")
        self.nav_contact_link = page.locator("[data-test='nav-contact']")
        self.nav_sign_in_link = page.locator("[data-test='nav-sign-in']")
        self.language_select_button = page.locator("[data-test='language-select']")
        self.lang_de_link = page.locator("[data-test='lang-de']")
        self.lang_el_link = page.locator("[data-test='lang-el']")
        self.lang_en_link = page.locator("[data-test='lang-en']")
        self.lang_es_link = page.locator("[data-test='lang-es']")
        self.lang_fr_link = page.locator("[data-test='lang-fr']")
        self.lang_nl_link = page.locator("[data-test='lang-nl']")
        self.lang_tr_link = page.locator("[data-test='lang-tr']")
        self.chat_toggle_button = page.locator("[data-test='chat-toggle']")

        # Login Page elements
        self.login_form = page.locator("[data-test='login-form']")
        self.email_input = page.locator("[data-test='email']")
        self.password_input = page.locator("[data-test='password']")
        self.login_submit_button = page.locator("[data-test='login-submit']")
        self.register_link = page.locator("[data-test='register-link']")
        self.forgot_password_link = page.locator("[data-test='forgot-password-link']")

        # Register Page elements
        self.register_form = page.locator("[data-test='register-form']")
        self.first_name_input = page.locator("[data-test='first-name']")
        self.last_name_input = page.locator("[data-test='last-name']")
        self.dob_input = page.locator("[data-test='dob']")
        self.country_select = page.locator("[data-test='country']")
        self.postal_code_input = page.locator("[data-test='postal_code']")
        self.house_number_input = page.locator("[data-test='house_number']")
        self.street_input = page.locator("[data-test='street']")
        self.city_input = page.locator("[data-test='city']")
        self.state_input = page.locator("[data-test='state']")
        self.phone_input = page.locator("[data-test='phone']")
        self.register_submit_button = page.locator("[data-test='register-submit']")

    def navigate_to_login(self, base_url: str):
        self.page.goto(f"{base_url}/auth/login")
        self.page.wait_for_timeout(1500)

    def navigate_to_register(self, base_url: str):
        self.page.goto(f"{base_url}/auth/register")
        self.page.wait_for_timeout(1500)

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_submit_button.click()
        self.page.wait_for_timeout(1500)

    def register_account(
        self,
        first_name: str,
        last_name: str,
        dob: str,
        country_index: int,
        postal_code: str,
        house_number: str,
        street: str,
        city: str,
        state: str,
        phone: str,
        email: str,
        password: str,
    ):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.dob_input.fill(dob)
        self.country_select.select_option(index=country_index)
        self.postal_code_input.fill(postal_code)
        self.house_number_input.fill(house_number)
        self.street_input.fill(street)
        self.city_input.fill(city)
        self.state_input.fill(state)
        self.phone_input.fill(phone)
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.register_submit_button.click()
        self.page.wait_for_timeout(1500)
