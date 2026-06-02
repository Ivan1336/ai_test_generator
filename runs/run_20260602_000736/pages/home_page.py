from playwright.sync_api import Page
import time

class HomePage:
    def __init__(self, page: Page):
        self.page = page

        # Navigation elements
        self.nav_home_link = page.locator("[data-test='nav-home']")
        self.nav_categories_button = page.locator("[data-test='nav-categories']")
        self.nav_hand_tools_link = page.locator("[data-test='nav-hand-tools']")
        self.nav_power_tools_link = page.locator("[data-test='nav-power-tools']")
        self.nav_other_link = page.locator("[data-test='nav-other']")
        self.nav_special_tools_link = page.locator("[data-test='nav-special-tools']")
        self.nav_rentals_link = page.locator("[data-test='nav-rentals']")
        self.nav_contact_link = page.locator("[data-test='nav-contact']")
        self.nav_sign_in_link = page.locator("[data-test='nav-sign-in']")
        self.language_select_button = page.locator("[data-test='language-select']")
        self.lang_de_link = page.locator("[data-test='lang-de']")
        self.lang_el_link = page.locator("[data-test='lang-el']")
        self.lang_en_link = page.locator("[data-test='lang-en']")
        self.lang_es_link = page.locator("[data-test='lang-es']")
        self.lang_fr_link = page.locator("[data-test='lang-fr']")
        self.lang_nl_link = page.locator("[data-test='lang-nl']")
        self.lang_tr_link = page.locator("[data-test='lang-tr']")

        # Filters and Search elements
        self.filters_link = page.locator("[data-test='filters']") # Mobile only
        self.sort_dropdown = page.locator("[data-test='sort']")
        self.search_query_input = page.locator("[data-test='search-query']")
        self.search_reset_button = page.locator("[data-test='search-reset']")
        self.search_submit_button = page.locator("[data-test='search-submit']")

        # Category filters (using exact IDs from snapshot)
        self.category_filter_01KT2FSMT5M4WBZPXDDE7KBF26 = page.locator("[data-test='category-01KT2FSMT5M4WBZPXDDE7KBF26']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N1 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N1']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N2 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N2']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N3 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N3']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N4 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N4']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N5 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N5']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N6 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N6']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N7 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N7']")
        self.category_filter_01KT2FSMT5M4WBZPXDDE7KBF27 = page.locator("[data-test='category-01KT2FSMT5M4WBZPXDDE7KBF27']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N8 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N8']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97N9 = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N9']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97NA = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NA']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97NB = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NB']")
        self.category_filter_01KT2FSMT5M4WBZPXDDE7KBF28 = page.locator("[data-test='category-01KT2FSMT5M4WBZPXDDE7KBF28']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97NC = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NC']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97ND = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97ND']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97NE = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NE']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97NF = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NF']")
        self.category_filter_01KT2FSMTNQV5A8D3G8RGF97NG = page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NG']")

        # Brand filters (using exact IDs from snapshot)
        self.brand_filter_01KT2FSMG10S1K431KR75H11ZZ = page.locator("[data-test='brand-01KT2FSMG10S1K431KR75H11ZZ']")
        self.brand_filter_01KT2FSMG10S1K431KR75H1200 = page.locator("[data-test='brand-01KT2FSMG10S1K431KR75H1200']")
        self.brand_filter_01kt2fxkejqksaa3fjr6p46128 = page.locator("[data-test='brand-01kt2fxkejqksaa3fjr6p46128']")

        self.eco_friendly_filter = page.locator("[data-test='eco-friendly-filter']")

        # Product cards and pagination
        self.product_cards = page.locator("[data-test^='product-']")
        self.product_titles = page.locator("[data-test^='product-'] .card-title")
        self.compare_buttons = page.locator("[data-test='compare-btn']")
        self.pagination_prev_link = page.locator("[data-test='pagination-prev']")
        self.pagination_next_link = page.locator("[data-test='pagination-next']")
        self.chat_toggle_button = page.locator("[data-test='chat-toggle']")

    def navigate_to_home(self, base_url: str):
        self.page.goto(base_url)
        self.page.wait_for_timeout(1500)

    def search_for_product(self, query: str):
        self.search_query_input.fill(query)
        self.search_submit_button.click()
        self.page.wait_for_timeout(1500)

    def apply_sort_option(self, option_value: str):
        self.sort_dropdown.select_option(value=option_value)
        self.page.wait_for_timeout(1500)

    def apply_category_filter(self, category_test_id: str):
        # CRITICAL: Filters sidebar is already visible on desktop, do not click 'filters' button
        filter_checkbox = self.page.locator(f"[data-test='{category_test_id}']")
        filter_checkbox.click(force=True)
        self.page.wait_for_timeout(1500)

    def get_product_card_count(self) -> int:
        return self.product_cards.count()

    def get_product_title_texts(self) -> list[str]:
        return self.product_titles.all_text_contents()
