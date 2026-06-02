import pytest
from playwright.sync_api import Page, expect
from pages.auth_page import AuthPage
import random
import string
from datetime import datetime, timedelta

# Helper functions for data generation
def generate_random_email():
    return f"testuser_{random.randint(1000, 9999)}@example.com"

def generate_random_password(length=12):
    # CRITICAL PASSWORD COMPLEXITY & GENERATION RULE: 12-15 chars, @#$%*
    chars = string.ascii_letters + string.digits + "@#$%*"
    password = ''.join(random.choice(chars) for _ in range(length))
    # Ensure at least one uppercase, one lowercase, one digit, one special char
    password = list(password)
    random.shuffle(password)
    password[0] = random.choice(string.ascii_uppercase)
    password[1] = random.choice(string.ascii_lowercase)
    password[2] = random.choice(string.digits)
    password[3] = random.choice("@#$%*")
    random.shuffle(password)
    return "".join(password)

def generate_random_phone():
    # CRITICAL REGISTRATION LOGIC: Phone numbers MUST contain ONLY digits
    return f"1{random.randint(100, 999)}{random.randint(100, 999)}{random.randint(1000, 9999)}"

def generate_random_dob():
    # DOB must be 'YYYY-MM-DD', e.g., 18-65 years ago
    today = datetime.now()
    min_age_date = today - timedelta(days=65*365)
    max_age_date = today - timedelta(days=18*365)
    random_date = min_age_date + (max_age_date - min_age_date) * random.random()
    return random_date.strftime("%Y-%m-%d")

def generate_random_string(length=8):
    return ''.join(random.choice(string.ascii_letters) for i in range(length))

@pytest.fixture
def auth_page(page: Page, config) -> AuthPage:
    """Fixture to provide an AuthPage object."""
    return AuthPage(page)

@pytest.mark.parametrize(
    "email, password, expected_success, expected_keywords",
    [
        pytest.param("<<EXISTING_EMAIL>>", "<<EXISTING_PASSWORD>>", True, ["My account", "Sign out"], id="valid_login"),
        pytest.param(generate_random_email(), generate_random_password(), False, ["invalid"], id="non_existent_user"),
        pytest.param("invalid-email", generate_random_password(), False, ["invalid"], id="invalid_email_format"),
        pytest.param("<<EXISTING_EMAIL>>", "wrongpassword", False, ["invalid"], id="wrong_password"),
        pytest.param("", generate_random_password(), False, ["required"], id="empty_email"),
        pytest.param("<<EXISTING_EMAIL>>", "", False, ["required"], id="empty_password"),
        pytest.param("a@b.c", "short", False, ["minimal"], id="short_password"), # Assuming minimal length error
        pytest.param("test@test.com", "P@ssword12345678901234567890", False, ["maximal"], id="long_password"), # Assuming maximal length error
    ],
)
def test_user_login(auth_page: AuthPage, config, email: str, password: str, expected_success: bool, expected_keywords: list[str]):
    """Tests user login functionality with various credentials."""
    auth_page.navigate_to_login(config["base_url"])

    # CRITICAL NAMEERROR AVOIDANCE: Resolve placeholders inside the test function
    if email == "<<EXISTING_EMAIL>>":
        email = config["existing_user"]["email"]
    if password == "<<EXISTING_PASSWORD>>":
        password = config["existing_user"]["password"]

    auth_page.login(email, password)

    if expected_success:
        expect(auth_page.page).to_have_url(f"{config['base_url']}/account") # Assuming redirect to /account on success
        # CRITICAL ASSERTION RULE: Loop through keywords for to_contain_text
        for kw in expected_keywords:
            expect(auth_page.page.locator("body")).to_contain_text(kw, ignore_case=True)
    else:
        expect(auth_page.page).to_have_url(f"{config['base_url']}/auth/login") # Should stay on login page
        # CRITICAL LOOSE VALIDATION KEYWORDS RULE: Use single-word keywords
        for kw in expected_keywords:
            expect(auth_page.page.locator("body")).to_contain_text(kw, ignore_case=True)

@pytest.mark.parametrize(
    "first_name, last_name, dob, country_index, postal_code, house_number, street, city, state, phone, email, password, expected_success, expected_keywords",
    [
        pytest.param(
            generate_random_string(5), generate_random_string(7), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            True, ["Login"], id="valid_registration"
        ),
        pytest.param(
            "", generate_random_string(7), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_first_name"
        ),
        pytest.param(
            generate_random_string(5), "", generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_last_name"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(7), "1900-01-01", 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["invalid"], id="invalid_dob_too_old" # Assuming validation for age
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(7), generate_random_dob(), 1, "123", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["minimal"], id="short_postal_code"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(7), generate_random_dob(), 1, "12345", "abc", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["invalid"], id="invalid_house_number"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(7), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), "<<EXISTING_EMAIL>>", generate_random_password(),
            False, ["exist"], id="duplicate_email"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(7), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), "short",
            False, ["minimal"], id="short_password_reg"
        ),
    ],
)
def test_user_registration(auth_page: AuthPage, config,
                           first_name: str, last_name: str, dob: str, country_index: int,
                           postal_code: str, house_number: str, street: str, city: str, state: str,
                           phone: str, email: str, password: str,
                           expected_success: bool, expected_keywords: list[str]):
    """Tests user registration functionality with various data."""
    auth_page.navigate_to_register(config["base_url"])

    # CRITICAL NAMEERROR AVOIDANCE: Resolve placeholders inside the test function
    if email == "<<EXISTING_EMAIL>>":
        email = config["existing_user"]["email"]

    auth_page.register(first_name, last_name, dob, country_index,
                       postal_code, house_number, street, city, state,
                       phone, email, password)

    if expected_success:
        # Assuming successful registration redirects to login page or shows login form
        expect(auth_page.page).to_have_url(f"{config['base_url']}/auth/login")
        expect(auth_page.login_form).to_be_visible()
        for kw in expected_keywords:
            expect(auth_page.page.locator("body")).to_contain_text(kw, ignore_case=True)
    else:
        expect(auth_page.page).to_have_url(f"{config['base_url']}/auth/register") # Should stay on register page
        for kw in expected_keywords:
            expect(auth_page.page.locator("body")).to_contain_text(kw, ignore_case=True)
