import pytest
from playwright.sync_api import Page, expect
from pages.auth_page import AuthPage
import random
import string
from datetime import datetime, timedelta

# Helper functions for generating test data
def generate_random_email() -> str:
    return f"testuser_{''.join(random.choices(string.ascii_lowercase + string.digits, k=8))}@example.com"

def generate_random_password() -> str:
    # 12-15 chars, at least one uppercase, one lowercase, one digit, one special char from @#$%*
    length = random.randint(12, 15)
    special_chars = "@#$%*"
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(special_chars)
    ]
    remaining_length = length - len(password)
    all_chars = string.ascii_letters + string.digits + special_chars
    password.extend(random.choices(all_chars, k=remaining_length))
    random.shuffle(password)
    return "".join(password)

def generate_random_phone() -> str:
    return ''.join(random.choices(string.digits, k=10)) # 10 digits

def generate_random_dob() -> str:
    start_date = datetime(1950, 1, 1)
    end_date = datetime(2000, 12, 31)
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    random_number_of_days = random.randrange(days_between_dates)
    random_date = start_date + timedelta(days=random_number_of_days)
    return random_date.strftime("%Y-%m-%d")

def generate_random_string(length: int = 10) -> str:
    return ''.join(random.choices(string.ascii_letters, k=length))

@pytest.fixture
def auth_page(page: Page, config) -> AuthPage:
    """Fixture to provide an AuthPage object."""
    auth_page_obj = AuthPage(page)
    return auth_page_obj

@pytest.mark.parametrize(
    "email, password, expected_success, expected_keywords",
    [
        pytest.param("<<EXISTING_EMAIL>>", "<<EXISTING_PASSWORD>>", True, ["My account", "Sign out"], id="valid_login"),
        pytest.param(generate_random_email(), generate_random_password(), False, ["invalid"], id="invalid_credentials"),
        pytest.param("invalid-email", generate_random_password(), False, ["invalid"], id="malformed_email"),
        pytest.param("test@example.com", "wrongpass", False, ["invalid"], id="wrong_password"),
        pytest.param("", generate_random_password(), False, ["required"], id="empty_email"),
        pytest.param(generate_random_email(), "", False, ["required"], id="empty_password"),
        pytest.param(" ", generate_random_password(), False, ["required"], id="whitespace_email"),
        pytest.param(generate_random_email(), " ", False, ["required"], id="whitespace_password"),
    ],
)
def test_user_login(auth_page: AuthPage, config, email: str, password: str, expected_success: bool, expected_keywords: list[str]) -> None:
    """Test user login with various credentials."""
    auth_page.navigate_to_login(config["base_url"])

    # Resolve placeholders
    if email == "<<EXISTING_EMAIL>>":
        email = config["existing_user"]["email"]
    if password == "<<EXISTING_PASSWORD>>":
        password = config["existing_user"]["password"]

    auth_page.login(email, password)

    if expected_success:
        for keyword in expected_keywords:
            expect(auth_page.page.locator("body")).to_contain_text(keyword, ignore_case=True)
    else:
        for keyword in expected_keywords:
            expect(auth_page.page.locator("body")).to_contain_text(keyword, ignore_case=True)

@pytest.mark.parametrize(
    "first_name, last_name, dob, country_index, postal_code, house_number, street, city, state, phone, email, password, expected_success, expected_keywords",
    [
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            True, ["Login"], id="valid_registration"
        ),
        pytest.param(
            "", generate_random_string(8), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_first_name"
        ),
        pytest.param(
            generate_random_string(5), "", generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_last_name"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), "invalid-date", 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["invalid"], id="invalid_dob_format"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), "<<EXISTING_EMAIL>>", generate_random_password(),
            False, ["exist"], id="existing_email_registration"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), "short",
            False, ["minimal"], id="short_password"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "", "10", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_postal_code"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "12345", "", "Main St", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_house_number"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "12345", "10", "", "Anytown", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_street"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "12345", "10", "Main St", "", "Anystate", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_city"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "", generate_random_phone(), generate_random_email(), generate_random_password(),
            False, ["required"], id="empty_state"
        ),
        pytest.param(
            generate_random_string(5), generate_random_string(8), generate_random_dob(), 1, "12345", "10", "Main St", "Anytown", "Anystate", "abc", generate_random_email(), generate_random_password(),
            False, ["invalid"], id="invalid_phone_format"
        ),
    ],
)
def test_user_registration(
    auth_page: AuthPage, config,
    first_name: str, last_name: str, dob: str, country_index: int, postal_code: str,
    house_number: str, street: str, city: str, state: str, phone: str, email: str, password: str,
    expected_success: bool, expected_keywords: list[str]
) -> None:
    """Test user registration with various data combinations."""
    auth_page.navigate_to_register(config["base_url"])

    # Resolve placeholders
    if email == "<<EXISTING_EMAIL>>":
        email = config["existing_user"]["email"]

    auth_page.register(
        first_name, last_name, dob, country_index, postal_code,
        house_number, street, city, state, phone, email, password
    )

    if expected_success:
        # For successful registration, it often redirects to login page or shows a success message
        # We check for keywords that indicate successful registration or redirection to login
        for keyword in expected_keywords:
            expect(auth_page.page.locator("body")).to_contain_text(keyword, ignore_case=True)
        expect(auth_page.login_form).to_be_visible() # After successful registration, login form should be visible
    else:
        for keyword in expected_keywords:
            expect(auth_page.page.locator("body")).to_contain_text(keyword, ignore_case=True)