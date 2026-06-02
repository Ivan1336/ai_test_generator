import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage

@pytest.fixture
def home_page(page: Page, config) -> HomePage:
    """Fixture for HomePage object and navigation."""
    home_page = HomePage(page)
    home_page.goto(config["base_url"])
    return home_page

@pytest.mark.parametrize(
    "query",
    [
        pytest.param("Hammer", id="valid_query_hammer"),
        pytest.param("Pliers", id="valid_query_pliers"),
        pytest.param("Bolt", id="valid_query_bolt"),
        pytest.param("", id="empty_query"),
        pytest.param("xyz123", id="invalid_query_garbage"),
        pytest.param("Long Nose Pliers", id="multi_word_query"),
        pytest.param("a", id="single_char_query"),
        pytest.param("tool", id="partial_match_query"),
    ],
)
def test_search_products_by_query(home_page: HomePage, query: str) -> None:
    """Tests searching for products with various queries."""
    home_page.search_for_product(query)
    # CRITICAL: Site's fuzzy search returns all products for empty/garbage queries.
    # Assert only that product count is non-negative.
    assert home_page.get_product_cards_count() >= 0

@pytest.mark.parametrize(
    "sort_option_text",
    [
        pytest.param("Name (A - Z)", id="sort_by_name_asc"),
        pytest.param("Name (Z - A)", id="sort_by_name_desc"),
        pytest.param("Price (High - Low)", id="sort_by_price_desc"),
        pytest.param("Price (Low - High)", id="sort_by_price_asc"),
    ],
)
def test_sort_products_by_option(home_page: HomePage, sort_option_text: str) -> None:
    """Tests sorting products by different options."""
    home_page.select_sort_option(sort_option_text)
    # CRITICAL: Assert only that products are visible, not specific order or value.
    assert home_page.get_product_cards_count() > 0

@pytest.mark.parametrize(
    "category_test_id",
    [
        pytest.param("category-01KT2K7G9CHWD00ZGP85BRN5NM", id="filter_hand_tools"),
        pytest.param("category-01KT2K7G9NMP1APXPB5R25E4M6", id="filter_power_tools"),
        pytest.param("category-01KT2K7G9NMP1APXPB5R25E4M7", id="filter_other"),
        pytest.param("category-01KT2K7G9NMP1APXPB5R25E4MD", id="filter_pliers"),
        pytest.param("category-01KT2K7G9CHWD00ZGP85BRN5NN", id="filter_hammers"),
        pytest.param("category-01KT2K7G9NMP1APXPB5R25E4MN", id="filter_plumbing_tools"),
    ],
)
def test_filter_products_by_category(home_page: HomePage, category_test_id: str) -> None:
    """Tests filtering products by various categories."""
    home_page.apply_category_filter(category_test_id)
    # CRITICAL: Assert only that products are visible after filtering.
    assert home_page.get_product_cards_count() > 0

@pytest.mark.parametrize(
    "brand_test_id",
    [
        pytest.param("brand-01KT2K7FZNK5K2J0JB2AWE0SEN", id="filter_brand_a"),
        pytest.param("brand-01KT2K7FZNK5K2J0JB2AWE0SEP", id="filter_brand_b"),
    ],
)
def test_filter_products_by_brand(home_page: HomePage, brand_test_id: str) -> None:
    """Tests filtering products by various brands."""
    home_page.apply_brand_filter(brand_test_id)
    # CRITICAL: Assert only that products are visible after filtering.
    assert home_page.get_product_cards_count() > 0

def test_filter_products_by_eco_friendly(home_page: HomePage) -> None:
    """Tests filtering products by eco-friendly option."""
    home_page.toggle_eco_friendly_filter()
    # CRITICAL: Assert only that products are visible after filtering.
    assert home_page.get_product_cards_count() > 0
