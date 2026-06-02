from playwright.sync_api import Page, Locator

class AuthPage:
    def __init__(self, page: Page):
        self.page = page

        # Navigation elements (common to all pages)
        self.nav_home = page.locator("[data-test='nav-home']")
        self.nav_categories = page.locator("[data-test='nav-categories']")
        self.nav_hand_tools = page.locator("[data-test='nav-hand-tools']")
        self.nav_power_tools = page.locator("[data-test='nav-power-tools']")
        self.nav_other = page.locator("[data-test='nav-other']")
        self.nav_special_tools = page.locator("[data-test='nav-special-tools']")
        self.nav_rentals = page.locator("[data-test='nav-rentals']")
        self.nav_contact = page.locator("[data-test='nav-contact']")
        self.nav_sign_in = page.locator("[data-test='nav-sign-in']")
        self.language_select = page.locator("[data-test='language-select']")
        self.lang_de = page.locator("[data-test='lang-de']")
        self.lang_el = page.locator("[data-test='lang-el']")
        self.lang_en = page.locator("[data-test='lang-en']")
        self.lang_es = page.locator("[data-test='lang-es']")
        self.lang_fr = page.locator("[data-test='lang-fr']")
        self.lang_nl = page.locator("[data-test='lang-nl']")
        self.lang_tr = page.locator("[data-test='lang-tr']")
        self.chat_toggle = page.locator("[data-test='chat-toggle']")

        # Login page elements
        self.login_form = page.locator("[data-test='login-form']")
        self.login_email_input = page.locator("[data-test='email']")
        self.login_password_input = page.locator("[data-test='password']")
        self.login_submit_button = page.locator("[data-test='login-submit']")
        self.register_link = page.locator("[data-test='register-link']")
        self.forgot_password_link = page.locator("[data-test='forgot-password-link']")
        self.sign_in_with_google_button = page.get_by_role("button", name="Sign in with Google")

        # Register page elements
        self.register_form = page.locator("[data-test='register-form']")
        self.register_first_name_input = page.locator("[data-test='first-name']")
        self.register_last_name_input = page.locator("[data-test='last-name']")
        self.register_dob_input = page.locator("[data-test='dob']")
        self.register_country_select = page.locator("[data-test='country']")
        self.register_postal_code_input = page.locator("[data-test='postal_code']")
        self.register_house_number_input = page.locator("[data-test='house_number']")
        self.register_street_input = page.locator("[data-test='street']")
        self.register_city_input = page.locator("[data-test='city']")
        self.register_state_input = page.locator("[data-test='state']")
        self.register_phone_input = page.locator("[data-test='phone']")
        self.register_email_input = page.locator("[data-test='email']")
        self.register_password_input = page.locator("[data-test='password']")
        self.register_submit_button = page.locator("[data-test='register-submit']")

    def goto_login(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/auth/login")
        self.page.wait_for_timeout(1500)

    def goto_register(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/auth/register")
        self.page.wait_for_timeout(1500)

    def login(self, email: str, password: str) -> None:
        self.login_email_input.fill(email)
        self.login_password_input.fill(password)
        self.login_submit_button.click()
        self.page.wait_for_timeout(1500)

    def register(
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
    ) -> None:
        self.register_first_name_input.fill(first_name)
        self.register_last_name_input.fill(last_name)
        self.register_dob_input.fill(dob)
        self.register_country_select.select_option(index=country_index)
        self.register_postal_code_input.fill(postal_code)
        self.register_house_number_input.fill(house_number)
        self.register_street_input.fill(street)
        self.register_city_input.fill(city)
        self.register_state_input.fill(state)
        self.register_phone_input.fill(phone)
        self.register_email_input.fill(email)
        self.register_password_input.fill(password)
        self.register_submit_button.click()
        self.page.wait_for_timeout(1500)
