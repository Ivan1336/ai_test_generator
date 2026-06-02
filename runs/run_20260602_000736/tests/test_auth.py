import pytest
from playwright.sync_api import Page, expect
from pages.auth_page import AuthPage
import random
import string

def generate_random_email():
    return f"testuser_{''.join(random.choices(string.ascii_lowercase + string.digits, k=8))}@example.com"

def generate_random_password():
    chars = string.ascii_letters + string.digits + "@#$%*"
    return ''.join(random.choice(chars) for _ in range(random.randint(12, 15)))

def generate_random_phone_number():
    return ''.join(random.choices(string.digits, k=10))

@pytest.fixture
def auth_page(page: Page) -> AuthPage:
    """Fixture to provide an AuthPage object."""
    return AuthPage(page)

# --- Login Functionality Tests ---
@pytest.mark.parametrize(
    "email, password, expected_keywords, is_valid",
    [
        pytest.param("<<EXISTING_EMAIL>>", "<<EXISTING_PASSWORD>>", ["My account", "Sign out"], True, id="valid_credentials"),
        pytest.param("invalid@example.com", "wrongpass", ["invalid"], False, id="invalid_credentials"),
        pytest.param("<<EXISTING_EMAIL>>", "wrongpass", ["invalid"], False, id="valid_email_invalid_password"),
        pytest.param("wrong@example.com", "<<EXISTING_PASSWORD>>", ["invalid"], False, id="invalid_email_valid_password"),
        pytest.param("", "<<EXISTING_PASSWORD>>", ["required"], False, id="empty_email"),
        pytest.param("<<EXISTING_EMAIL>>", "", ["required"], False, id="empty_password"),
        pytest.param("", "", ["required"], False, id="empty_email_password"),
        pytest.param("notanemail", "password123", ["invalid"], False, id="malformed_email"),
    ],
)
def test_user_login(
    auth_page: AuthPage, config, email: str, password: str, expected_keywords: list[str], is_valid: bool
):
    # Resolve placeholders
    if email == "<<EXISTING_EMAIL>>":
        email = config["existing_user"]["email"]
    if password == "<<EXISTING_PASSWORD>>":
        password = config["existing_user"]["password"]

    auth_page.navigate_to_login(config["base_url"])
    auth_page.login(email, password)

    for keyword in expected_keywords:
        expect(auth_page.page.locator("body")).to_contain_text(keyword, ignore_case=True)

# --- Registration Functionality Tests ---
@pytest.mark.parametrize(
    "first_name, last_name, dob, country_index, postal_code, house_number, street, city, state, phone, email, password, expected_keywords, is_valid",
    [
        pytest.param(
            "John", "Doe", "1990-01-01", 1, "12345", "10", "Main St", "Anytown", "Anystate", "<<RANDOM_PHONE>>", "<<RANDOM_EMAIL>>", "<<RANDOM_PASSWORD>>",
            ["Login"], True, id="valid_registration"
        ),
        pytest.param(
            "Jane", "Smith", "1995-05-15", 1, "54321", "22", "Oak Ave", "Otherville", "Otherstate", "<<RANDOM_PHONE>>", "<<RANDOM_EMAIL>>", "<<RANDOM_PASSWORD>>",
            ["Login"], True, id="valid_registration_2"
        ),
        pytest.param(
            "", "Doe", "1990-01-01", 1, "12345", "10", "Main St", "Anytown", "Anystate", "<<RANDOM_PHONE>>", "<<RANDOM_EMAIL>>", "<<RANDOM_PASSWORD>>",
            ["required"], False, id="empty_first_name"
        ),
        pytest.param(
            "John", "", "1990-01-01", 1, "12345", "10", "Main St", "Anytown", "Anystate", "<<RANDOM_PHONE>>", "<<RANDOM_EMAIL>>", "<<RANDOM_PASSWORD>>",
            ["required"], False, id="empty_last_name"
        ),
        pytest.param(
            "John", "Doe", "", 1, "12345", "10", "Main St", "Anytown", "Anystate", "<<RANDOM_PHONE>>", "<<RANDOM_EMAIL>>", "<<RANDOM_PASSWORD>>",
            ["required"], False, id="empty_dob"
        ),
        pytest.param(
            "John", "Doe", "1990-01-01", 1, "", "10", "Main St", "Anytown", "Anystate", "<<RANDOM_PHONE>>", "<<RANDOM_EMAIL>>", "<<RANDOM_PASSWORD>>",
            ["required"], False, id="empty_postal_code"
        ),
        pytest.param(
            "John", "Doe", "1990-01-01", 1, "12345", "10", "Main St", "Anytown", "Anystate", "123", "<<RANDOM_EMAIL>>", "<<RANDOM_PASSWORD>>",
            ["minimal"], False, id="short_phone_number"
        ),
        pytest.param(
            "John", "Doe", "1990-01-01", 1, "12345", "10", "Main St", "Anytown", "Anystate", "<<RANDOM_PHONE>>", "invalid-email", "<<RANDOM_PASSWORD>>",
            ["invalid"], False, id="malformed_email_register"
        ),
        pytest.param(
            "John", "Doe", "1990-01-01", 1, "12345", "10", "Main St", "Anytown", "Anystate", "<<RANDOM_PHONE>>", "<<RANDOM_EMAIL>>", "short",
            ["minimal"], False, id="short_password_register"
        ),
    ],
)
def test_user_registration(
    auth_page: AuthPage,
    config,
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
    expected_keywords: list[str],
    is_valid: bool,
):
    # Resolve placeholders
    if email == "<<RANDOM_EMAIL>>":
        email = generate_random_email()
    if password == "<<RANDOM_PASSWORD>>":
        password = generate_random_password()
    if phone == "<<RANDOM_PHONE>>":
        phone = generate_random_phone_number()

    auth_page.navigate_to_register(config["base_url"])
    auth_page.register_account(
        first_name, last_name, dob, country_index, postal_code, house_number, street, city, state, phone, email, password
    )

    for keyword in expected_keywords:
        expect(auth_page.page.locator("body")).to_contain_text(keyword, ignore_case=True)

    if is_valid:
        # After successful registration, it should redirect to login page or show login form
        expect(auth_page.login_form).to_be_visible()
        expect(auth_page.email_input).to_be_visible()
    else:
        # For invalid cases, the register form should still be visible or error messages present
        expect(auth_page.register_form).to_be_visible()
