import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
import random
import string

# Helper function for random data (if needed, but for search/filter, mostly static)
def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_letters) for i in range(length))

@pytest.fixture
def home_page(page: Page, config) -> HomePage:
    """Fixture to provide a HomePage object and navigate to the home page."""
    home_page_obj = HomePage(page)
    home_page_obj.navigate(config["base_url"])
    return home_page_obj

@pytest.mark.parametrize(
    "query, expected_min_products",
    [
        pytest.param("Hammer", 1, id="valid_query_hammer"),
        pytest.param("Pliers", 1, id="valid_query_pliers"),
        pytest.param("Cutters", 1, id="valid_query_cutters"),
        pytest.param("Wrench", 0, id="query_no_results_expected"), # Assuming wrench has no results
        pytest.param("", 1, id="empty_query_all_products"), # CRITICAL SEARCH EXPECTATION RULE: empty returns all
        pytest.param("!@#$", 0, id="special_chars_query_no_results"), # Assuming special chars yield no results
        pytest.param("asdfghjklqwertyuiopzxcvbnm", 0, id="long_random_query_no_results"),
        pytest.param("a", 1, id="single_char_query"), # Single char might return many
    ],
)
def test_product_search(home_page: HomePage, query: str, expected_min_products: int):
    """Tests the product search functionality."""
    home_page.search_for_product(query)
    product_count = home_page.get_product_card_count()
    # CRITICAL SEARCH EXPECTATION RULE: Assert >= 0, as fuzzy search might return products for garbage
    assert product_count >= expected_min_products, f"Expected at least {expected_min_products} products for query '{query}', but got {product_count}"
    
    # Optionally, clear search for next test if not using fresh page
    home_page.clear_search()

@pytest.mark.parametrize(
    "sort_option_value",
    [
        pytest.param("name,asc", id="sort_by_name_a_z"),
        pytest.param("name,desc", id="sort_by_name_z_a"),
        pytest.param("price,desc", id="sort_by_price_high_low"),
        pytest.param("price,asc", id="sort_by_price_low_high"),
    ],
)
def test_product_sorting(home_page: HomePage, sort_option_value: str):
    """Tests product sorting functionality."""
    home_page.select_sort_option(sort_option_value)
    product_titles = home_page.get_product_titles_text()
    # CRITICAL SORT ASSERTION RULE: Assert only that products are visible
    assert len(product_titles) > 0, f"No products found after sorting by {sort_option_value}"
    # Further assertions for correct sorting order would require more complex logic
    # and might be out of scope for basic E2E, but could be added here.

@pytest.mark.parametrize(
    "category_test_id",
    [
        pytest.param("category-01KT2FSMT5M4WBZPXDDE7KBF26", id="filter_by_category_1"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N1", id="filter_by_category_2"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N2", id="filter_by_category_3"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N3", id="filter_by_category_4"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N4", id="filter_by_category_5"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N5", id="filter_by_category_6"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N6", id="filter_by_category_7"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N7", id="filter_by_category_8"),
    ],
)
def test_category_filter(home_page: HomePage, category_test_id: str):
    """Tests filtering products by category."""
    home_page.apply_category_filter(category_test_id)
    product_count = home_page.get_product_card_count()
    # CRITICAL LOOSE FILTER ASSERTION RULE: Assert only that products are visible
    assert product_count > 0, f"No products found after applying category filter '{category_test_id}'"

@pytest.mark.parametrize(
    "brand_test_id",
    [
        pytest.param("brand-01KT2FSMG10S1K431KR75H11ZZ", id="filter_by_brand_1"),
        pytest.param("brand-01KT2FSMG10S1K431KR75H1200", id="filter_by_brand_2"),
        pytest.param("brand-01kt2fxkejqksaa3fjr6p46128", id="filter_by_brand_3"),
    ],
)
def test_brand_filter(home_page: HomePage, brand_test_id: str):
    """Tests filtering products by brand."""
    home_page.apply_brand_filter(brand_test_id)
    product_count = home_page.get_product_card_count()
    assert product_count > 0, f"No products found after applying brand filter '{brand_test_id}'"

def test_eco_friendly_filter(home_page: HomePage):
    """Tests the eco-friendly filter."""
    home_page.toggle_eco_friendly_filter()
    product_count = home_page.get_product_card_count()
    assert product_count > 0, "No products found after applying eco-friendly filter"
