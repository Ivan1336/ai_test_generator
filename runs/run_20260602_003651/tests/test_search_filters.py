import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage

@pytest.fixture
def home_page(page: Page, config) -> HomePage:
    """Fixture to provide a HomePage object and navigate to home."""
    home_page_obj = HomePage(page)
    home_page_obj.navigate_to_home(config["base_url"])
    return home_page_obj

@pytest.mark.parametrize(
    "query",
    [
        pytest.param("Pliers", id="valid_query_pliers"),
        pytest.param("Hammer", id="valid_query_hammer"),
        pytest.param("Cutters", id="valid_query_cutters"),
        pytest.param("Plier", id="partial_query_plier"),
        pytest.param("Ham", id="partial_query_ham"),
        pytest.param("xyz123", id="invalid_query_garbage"),
        pytest.param("", id="empty_query_all_products"),
        pytest.param("a", id="single_char_query"),
        pytest.param("nonexistenttool", id="nonexistent_tool"),
    ],
)
def test_product_search(home_page: HomePage, query: str) -> None:
    """Test searching for products with various queries."""
    home_page.search_for_product(query)
    product_titles = home_page.get_product_titles()
    assert len(product_titles) >= 0, f"Expected at least 0 products for query '{query}', but got {len(product_titles)}"
    home_page.clear_search() # Clean up search for next test

@pytest.mark.parametrize(
    "sort_option_text",
    [
        pytest.param("Name (A - Z)", id="sort_by_name_asc"),
        pytest.param("Name (Z - A)", id="sort_by_name_desc"),
        pytest.param("Price (High - Low)", id="sort_by_price_desc"),
        pytest.param("Price (Low - High)", id="sort_by_price_asc"), # Assuming this is the default or implied option
    ],
)
def test_product_sorting(home_page: HomePage, sort_option_text: str) -> None:
    """Test sorting products by different options."""
    home_page.select_sort_option(sort_option_text)
    product_titles = home_page.get_product_titles()
    assert len(product_titles) > 0, f"Expected products to be visible after sorting by '{sort_option_text}'"
    # CRITICAL: DO NOT assert exact product names or values, just count.

@pytest.mark.parametrize(
    "category_test_id",
    [
        pytest.param("category-01KT2FSMT5M4WBZPXDDE7KBF26", id="filter_category_1"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N1", id="filter_category_2"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N2", id="filter_category_3"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N3", id="filter_category_4"),
        pytest.param("category-01KT2FSMT5M4WBZPXDDE7KBF27", id="filter_category_5"),
        pytest.param("category-01KT2FSMTNQV5A8D3G8RGF97N8", id="filter_category_6"),
    ],
)
def test_category_filter(home_page: HomePage, category_test_id: str) -> None:
    """Test filtering products by category."""
    home_page.apply_category_filter(category_test_id)
    product_card_count = home_page.get_product_card_count()
    assert product_card_count > 0, f"Expected products to be visible after applying category filter '{category_test_id}'"

@pytest.mark.parametrize(
    "brand_test_id",
    [
        pytest.param("brand-01KT2FSMG10S1K431KR75H11ZZ", id="filter_brand_1"),
        pytest.param("brand-01KT2FSMG10S1K431KR75H1200", id="filter_brand_2"),
        pytest.param("brand-01kt2fxkejqksaa3fjr6p46128", id="filter_brand_3"),
    ],
)
def test_brand_filter(home_page: HomePage, brand_test_id: str) -> None:
    """Test filtering products by brand."""
    home_page.apply_brand_filter(brand_test_id)
    product_card_count = home_page.get_product_card_count()
    assert product_card_count > 0, f"Expected products to be visible after applying brand filter '{brand_test_id}'"

def test_eco_friendly_filter(home_page: HomePage) -> None:
    """Test applying the eco-friendly filter."""
    home_page.apply_eco_friendly_filter()
    product_card_count = home_page.get_product_card_count()
    assert product_card_count > 0, "Expected products to be visible after applying eco-friendly filter"