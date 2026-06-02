from playwright.sync_api import Page, Locator

class AuthPage:
    def __init__(self, page: Page):
        self.page = page
        # Navigation elements (consistent across pages)
        self.nav_home_link: Locator = page.locator("[data-test='nav-home']")
        self.nav_categories_button: Locator = page.locator("[data-test='nav-categories']")
        self.nav_hand_tools_link: Locator = page.locator("[data-test='nav-hand-tools']")
        self.nav_power_tools_link: Locator = page.locator("[data-test='nav-power-tools']")
        self.nav_other_link: Locator = page.locator("[data-test='nav-other']")
        self.nav_special_tools_link: Locator = page.locator("[data-test='nav-special-tools']")
        self.nav_rentals_link: Locator = page.locator("[data-test='nav-rentals']")
        self.nav_contact_link: Locator = page.locator("[data-test='nav-contact']")
        self.nav_sign_in_link: Locator = page.locator("[data-test='nav-sign-in']")

        # Language selection
        self.language_select_button: Locator = page.locator("[data-test='language-select']")
        self.lang_de_link: Locator = page.locator("[data-test='lang-de']")
        self.lang_el_link: Locator = page.locator("[data-test='lang-el']")
        self.lang_en_link: Locator = page.locator("[data-test='lang-en']")
        self.lang_es_link: Locator = page.locator("[data-test='lang-es']")
        self.lang_fr_link: Locator = page.locator("[data-test='lang-fr']")
        self.lang_nl_link: Locator = page.locator("[data-test='lang-nl']")
        self.lang_tr_link: Locator = page.locator("[data-test='lang-tr']")

        # Login page elements
        self.login_email_input: Locator = page.locator("[data-test='email']")
        self.login_password_input: Locator = page.locator("[data-test='password']")
        self.login_submit_button: Locator = page.locator("[data-test='login-submit']")
        self.register_account_link: Locator = page.locator("[data-test='register-link']")
        self.forgot_password_link: Locator = page.locator("[data-test='forgot-password-link']")
        self.login_form: Locator = page.locator("[data-test='login-form']") # The form itself

        # Register page elements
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
        self.register_form: Locator = page.locator("[data-test='register-form']") # The form itself

        # Chat toggle
        self.chat_toggle_button: Locator = page.locator("[data-test='chat-toggle']")

    def navigate_to_login(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/auth/login")
        self.page.wait_for_timeout(1500)

    def navigate_to_register(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/auth/register")
        self.page.wait_for_timeout(1500)

    def login(self, email: str, password: str) -> None:
        self.login_email_input.fill(email)
        self.login_password_input.fill(password)
        self.login_submit_button.click()
        self.page.wait_for_timeout(1500)

    def register(self, first_name: str, last_name: str, dob: str, country_index: int, postal_code: str,
                 house_number: str, street: str, city: str, state: str, phone: str, email: str, password: str) -> None:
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