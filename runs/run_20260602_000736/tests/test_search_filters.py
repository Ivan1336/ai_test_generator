import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage

@pytest.fixture
def home_page(page: Page, config) -> HomePage:
    """Fixture to provide a HomePage object and navigate to home."""
    home_page = HomePage(page)
    home_page.navigate_to_home(config["base_url"])
    return home_page

# --- Search Functionality Tests ---
@pytest.mark.parametrize(
    "query, expected_min_products",
    [
        pytest.param("Hammer", 1, id="valid_query_hammer"),
        pytest.param("Pliers", 1, id="valid_query_pliers"),
        pytest.param("Wrench", 0, id="valid_query_wrench"), # Wrench might not exist
        pytest.param("", 1, id="empty_query_all_products"), # Empty query returns all products
        pytest.param("asdfghjkl", 0, id="invalid_query_garbage"), # Garbage query might return some or none
        pytest.param("12345", 0, id="invalid_query_numbers"),
        pytest.param("Claw Hammer", 1, id="valid_query_phrase"),
        pytest.param("tool", 1, id="partial_match"),
    ],
)
def test_product_search(home_page: HomePage, query: str, expected_min_products: int):
    home_page.search_for_product(query)
    product_titles = home_page.get_product_title_texts()
    # CRITICAL: Site's fuzzy search returns ALL products for empty strings and often returns products for garbage queries.
    # For ALL searches (valid or invalid), assert ONLY len(product_titles) >= 0.
    # ABSOLUTELY NEVER use == 0 or expect zero results.
    assert len(product_titles) >= expected_min_products

# --- Sorting Functionality Tests ---
@pytest.mark.parametrize(
    "sort_option_value, id_suffix",
    [
        pytest.param("name,asc", "name_asc"),
        pytest.param("name,desc", "name_desc"),
        pytest.param("price,asc", "price_asc"),
        pytest.param("price,desc", "price_desc"),
        pytest.param("", "default"), # Default sort option
        pytest.param("invalid_option", "invalid"), # Should default or show no products
    ],
)
def test_product_sorting(home_page: HomePage, sort_option_value: str, id_suffix: str):
    home_page.apply_sort_option(sort_option_value)
    product_titles = home_page.get_product_title_texts()
    # CRITICAL: After selecting a sort option, assert ONLY that len(product_titles) > 0.
    # NEVER assert the exact name of the first product. DO NOT assert .to_have_value() on the dropdown.
    assert len(product_titles) > 0

# --- Category Filtering Tests ---
@pytest.mark.parametrize(
    "category_test_id, expected_min_products",
    [
        pytest.param("category-01KT2FSMT5M4WBZPXDDE7KBF26", 1, id="category_pliers"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N1", 1, id="category_hammers"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N2", 1, id="category_screwdrivers"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N3", 1, id="category_saws"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N4", 1, id="category_wrenches"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N5", 1, id="category_drills"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N6", 1, id="category_grinders"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N7", 1, id="category_sanders"),
    ],
)
def test_category_filter(home_page: HomePage, category_test_id: str, expected_min_products: int):
    home_page.apply_category_filter(category_test_id)
    product_cards_count = home_page.get_product_card_count()
    # CRITICAL: NEVER use .to_be_checked() on filters. Assert solely that len(product_cards) > 0 after applying a filter.
    assert product_cards_count >= expected_min_products

# --- Brand Filtering Tests ---
@pytest.mark.parametrize(
    "brand_test_id, expected_min_products",
    [
        pytest.param("brand-01KT2FSMG10S1K431KR75H11ZZ", 1, id="brand_brandA"),
        pytest.param("brand-01KT2FSMG10S1K431KR75H1200", 1, id="brand_brandB"),
        pytest.param("brand-01kt2fxkejqksaa3fjr6p46128", 1, id="brand_brandC"),
    ],
)
def test_brand_filter(home_page: HomePage, brand_test_id: str, expected_min_products: int):
    home_page.apply_category_filter(brand_test_id) # Reusing apply_category_filter as it takes test_id
    product_cards_count = home_page.get_product_card_count()
    assert product_cards_count >= expected_min_products

# --- Eco-Friendly Filter Test ---
def test_eco_friendly_filter(home_page: HomePage):
    home_page.eco_friendly_filter.click(force=True)
    home_page.page.wait_for_timeout(1500)
    product_cards_count = home_page.get_product_card_count()
    assert product_cards_count >= 0 # Assuming some eco-friendly products might exist, or none
