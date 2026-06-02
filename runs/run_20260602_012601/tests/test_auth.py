import pytest
from playwright.sync_api import Page, expect
from pages.auth_page import AuthPage
from faker import Faker
import random

fake = Faker()

def generate_random_email() -> str:
    return fake.email()

def generate_random_password() -> str:
    # 12-15 chars, at least one uppercase, one lowercase, one digit, one special char from @#$%*
    password = fake.password(length=random.randint(12, 15), special_chars=True, digits=True, upper_case=True, lower_case=True)
    # Ensure only allowed special characters
    allowed_special_chars = "@#$%*"
    new_password = ""
    for char in password:
        if char.isalnum() or char in allowed_special_chars:
            new_password += char
    # If no allowed special char, add one
    if not any(char in new_password for char in allowed_special_chars):
        new_password += random.choice(allowed_special_chars)
    # Ensure length constraint after modification
    return new_password[:15] if len(new_password) > 15 else new_password

def generate_random_phone() -> str:
    # Phone numbers MUST contain ONLY digits
    return fake.numerify(text='###########') # 11 digits

def generate_random_dob() -> str:
    return fake.date_of_birth(minimum_age=18, maximum_age=65).strftime('%Y-%m-%d')

@pytest.fixture
def auth_page(page: Page, config) -> AuthPage:
    """Fixture for AuthPage object."""
    auth_page = AuthPage(page)
    return auth_page

@pytest.mark.parametrize(
    "email,password",
    [
        pytest.param("<<EXISTING_EMAIL>>", "<<EXISTING_PASSWORD>>", id="valid_credentials"),
        pytest.param(generate_random_email(), generate_random_password(), id="new_valid_user"),
    ],
)
def test_successful_login(auth_page: AuthPage, config, email: str, password: str) -> None:
    """Tests successful user login."""
    auth_page.goto_login(config["base_url"])

    if email == "<<EXISTING_EMAIL>>":
        email = config["existing_user"]["email"]
    if password == "<<EXISTING_PASSWORD>>":
        password = config["existing_user"]["password"]

    auth_page.login(email, password)
    expect(auth_page.page.locator("body")).to_contain_text("My account", ignore_case=True)
    expect(auth_page.page.locator("body")).to_contain_text("Sign out", ignore_case=True)

@pytest.mark.parametrize(
    "email,password,expected_keywords",
    [
        pytest.param("invalid@example.com", "wrongpass", ["invalid"], id="invalid_credentials"),
        pytest.param("<<EXISTING_EMAIL>>", "wrongpass", ["invalid"], id="existing_user_wrong_pass"),
        pytest.param("", "password123", ["required"], id="empty_email"),
        pytest.param("test@example.com", "", ["required"], id="empty_password"),
        pytest.param("not-an-email", "password123", ["invalid"], id="malformed_email"),
        pytest.param("", "", ["required"], id="empty_all"),
    ],
)
def test_unsuccessful_login(auth_page: AuthPage, config, email: str, password: str, expected_keywords: list[str]) -> None:
    """Tests unsuccessful user login with invalid credentials."""
    auth_page.goto_login(config["base_url"])

    if email == "<<EXISTING_EMAIL>>":
        email = config["existing_user"]["email"]

    auth_page.login(email, password)
    for keyword in expected_keywords:
        expect(auth_page.page.locator("body")).to_contain_text(keyword, ignore_case=True)

@pytest.mark.parametrize(
    "first_name,last_name,dob,country_index,postal_code,house_number,street,city,state,phone,email,password",
    [
        pytest.param(
            fake.first_name(), fake.last_name(), generate_random_dob(), 1, fake.postcode(), fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), generate_random_email(), generate_random_password(),
            id="valid_registration"
        ),
        pytest.param(
            fake.first_name(), fake.last_name(), generate_random_dob(), 2, fake.postcode(), fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), generate_random_email(), generate_random_password(),
            id="valid_registration_another_country"
        ),
    ],
)
def test_successful_registration(auth_page: AuthPage, config, first_name: str, last_name: str, dob: str, country_index: int, postal_code: str, house_number: str, street: str, city: str, state: str, phone: str, email: str, password: str) -> None:
    """Tests successful user registration."""
    auth_page.goto_register(config["base_url"])
    auth_page.register(
        first_name, last_name, dob, country_index, postal_code, house_number, street, city, state, phone, email, password
    )
    expect(auth_page.page.locator("body")).to_contain_text("Login", ignore_case=True)
    expect(auth_page.login_form).to_be_visible()

@pytest.mark.parametrize(
    "first_name,last_name,dob,country_index,postal_code,house_number,street,city,state,phone,email,password,expected_keywords",
    [
        pytest.param(
            "", fake.last_name(), generate_random_dob(), 1, fake.postcode(), fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), generate_random_email(), generate_random_password(),
            ["required"], id="empty_first_name"
        ),
        pytest.param(
            fake.first_name(), "", generate_random_dob(), 1, fake.postcode(), fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), generate_random_email(), generate_random_password(),
            ["required"], id="empty_last_name"
        ),
        pytest.param(
            fake.first_name(), fake.last_name(), "", 1, fake.postcode(), fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), generate_random_email(), generate_random_password(),
            ["required"], id="empty_dob"
        ),
        pytest.param(
            fake.first_name(), fake.last_name(), "1990-01-01", 0, fake.postcode(), fake.building_number(), # country_index 0 is 'Your country *'
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), generate_random_email(), generate_random_password(),
            ["required"], id="no_country_selected"
        ),
        pytest.param(
            fake.first_name(), fake.last_name(), generate_random_dob(), 1, "", fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), generate_random_email(), generate_random_password(),
            ["required"], id="empty_postal_code"
        ),
        pytest.param(
            fake.first_name(), fake.last_name(), generate_random_dob(), 1, fake.postcode(), fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), "invalid-phone", generate_random_email(), generate_random_password(),
            ["invalid"], id="invalid_phone_format"
        ),
        pytest.param(
            fake.first_name(), fake.last_name(), generate_random_dob(), 1, fake.postcode(), fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), "invalid-email", generate_random_password(),
            ["invalid"], id="invalid_email_format"
        ),
        pytest.param(
            fake.first_name(), fake.last_name(), generate_random_dob(), 1, fake.postcode(), fake.building_number(),
            fake.street_name(), fake.city(), fake.state(), generate_random_phone(), generate_random_email(), "short",
            ["minimal"], id="password_too_short"
        ),
    ],
)
def test_unsuccessful_registration(auth_page: AuthPage, config, first_name: str, last_name: str, dob: str, country_index: int, postal_code: str, house_number: str, street: str, city: str, state: str, phone: str, email: str, password: str, expected_keywords: list[str]) -> None:
    """Tests unsuccessful user registration with invalid data."""
    auth_page.goto_register(config["base_url"])
    auth_page.register(
        first_name, last_name, dob, country_index, postal_code, house_number, street, city, state, phone, email, password
    )
    for keyword in expected_keywords:
        expect(auth_page.page.locator("body")).to_contain_text(keyword, ignore_case=True)
