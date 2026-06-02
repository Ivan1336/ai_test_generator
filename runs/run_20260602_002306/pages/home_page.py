from playwright.sync_api import Page, Locator
import time # For wait_for_timeout

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        # Navigation elements
        self.nav_home_link: Locator = page.locator("[data-test='nav-home']")
        self.nav_categories_button: Locator = page.locator("[data-test='nav-categories']")
        self.nav_hand_tools_link: Locator = page.locator("[data-test='nav-hand-tools']")
        self.nav_power_tools_link: Locator = page.locator("[data-test='nav-power-tools']")
        self.nav_other_link: Locator = page.locator("[data-test='nav-other']")
        self.nav_special_tools_link: Locator = page.locator("[data-test='nav-special-tools']")
        self.nav_rentals_link: Locator = page.locator("[data-test='nav-rentals']")
        self.nav_contact_link: Locator = page.locator("[data-test='nav-contact']")
        self.nav_sign_in_link: Locator = page.locator("[data-test='nav-sign-in']")
        
        # Language selector
        self.language_select_button: Locator = page.locator("[data-test='language-select']")
        self.lang_de_link: Locator = page.locator("[data-test='lang-de']")
        self.lang_el_link: Locator = page.locator("[data-test='lang-el']")
        self.lang_en_link: Locator = page.locator("[data-test='lang-en']")
        self.lang_es_link: Locator = page.locator("[data-test='lang-es']")
        self.lang_fr_link: Locator = page.locator("[data-test='lang-fr']")
        self.lang_nl_link: Locator = page.locator("[data-test='lang-nl']")
        self.lang_tr_link: Locator = page.locator("[data-test='lang-tr']")

        # Filters and search
        self.filters_button: Locator = page.locator("[data-test='filters']") # Mobile only
        self.sort_dropdown: Locator = page.locator("[data-test='sort']")
        self.search_query_input: Locator = page.locator("[data-test='search-query']")
        self.search_reset_button: Locator = page.locator("[data-test='search-reset']")
        self.search_submit_button: Locator = page.locator("[data-test='search-submit']")
        
        # Category filters (example, will list all)
        self.category_filters = {
            "category-01KT2FSMT5M4WBZPXDDE7KBF26": page.locator("[data-test='category-01KT2FSMT5M4WBZPXDDE7KBF26']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N1": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N1']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N2": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N2']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N3": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N3']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N4": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N4']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N5": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N5']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N6": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N6']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N7": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N7']"),
            "category-01KT2FSMT5M4WBZPXDDE7KBF27": page.locator("[data-test='category-01KT2FSMT5M4WBZPXDDE7KBF27']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N8": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N8']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97N9": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97N9']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97NA": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NA']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97NB": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NB']"),
            "category-01KT2FSMT5M4WBZPXDDE7KBF28": page.locator("[data-test='category-01KT2FSMT5M4WBZPXDDE7KBF28']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97NC": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NC']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97ND": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97ND']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97NE": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NE']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97NF": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NF']"),
            "category-01KT2FSMTNQV5A8D3G8RGF97NG": page.locator("[data-test='category-01KT2FSMTNQV5A8D3G8RGF97NG']")
        }
        
        # Brand filters (example, will list all)
        self.brand_filters = {
            "brand-01KT2FSMG10S1K431KR75H11ZZ": page.locator("[data-test='brand-01KT2FSMG10S1K431KR75H11ZZ']"),
            "brand-01KT2FSMG10S1K431KR75H1200": page.locator("[data-test='brand-01KT2FSMG10S1K431KR75H1200']"),
            "brand-01kt2fxkejqksaa3fjr6p46128": page.locator("[data-test='brand-01kt2fxkejqksaa3fjr6p46128']")
        }
        self.eco_friendly_filter: Locator = page.locator("[data-test='eco-friendly-filter']")

        # Product cards and related elements
        self.product_cards: Locator = page.locator("a[data-test^='product-']") # Generic locator for any product card
        self.product_titles: Locator = page.locator("a[data-test^='product-'] .card-title") # Assuming title is inside card
        self.compare_buttons: Locator = page.locator("[data-test='compare-btn']") # Multiple compare buttons

        # Pagination
        self.pagination_prev_link: Locator = page.locator("[data-test='pagination-prev']")
        self.pagination_next_link: Locator = page.locator("[data-test='pagination-next']")

        # Footer elements (example, will list all)
        self.github_repo_link: Locator = page.get_by_text("GitHub repo")
        self.privacy_policy_link: Locator = page.get_by_text("Privacy Policy")
        self.barn_images_link: Locator = page.get_by_text("Barn Images")
        self.unsplash_link: Locator = page.get_by_text("Unsplash")

        # Chat toggle
        self.chat_toggle_button: Locator = page.locator("[data-test='chat-toggle']")

    def navigate(self, base_url: str) -> None:
        """Navigates to the home page."""
        self.page.goto(f"{base_url}/")
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle

    def search_for_product(self, query: str) -> None:
        """Enters a search query and submits the search."""
        self.search_query_input.fill(query)
        self.search_submit_button.click()
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle

    def clear_search(self) -> None:
        """Clears the search query."""
        self.search_reset_button.click()
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle

    def select_sort_option(self, option_value: str) -> None:
        """Selects a sorting option from the dropdown."""
        self.sort_dropdown.select_option(value=option_value)
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle

    def apply_category_filter(self, category_test_id: str) -> None:
        """Clicks a category filter checkbox."""
        if category_test_id in self.category_filters:
            self.category_filters[category_test_id].click(force=True) # CRITICAL CATEGORY FILTER VISIBILITY RULE
            self.page.wait_for_load_state("networkidle")
            time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle
        else:
            raise ValueError(f"Category filter with test_id '{category_test_id}' not found.")

    def apply_brand_filter(self, brand_test_id: str) -> None:
        """Clicks a brand filter checkbox."""
        if brand_test_id in self.brand_filters:
            self.brand_filters[brand_test_id].click(force=True)
            self.page.wait_for_load_state("networkidle")
            time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle
        else:
            raise ValueError(f"Brand filter with test_id '{brand_test_id}' not found.")

    def toggle_eco_friendly_filter(self) -> None:
        """Toggles the eco-friendly filter."""
        self.eco_friendly_filter.click(force=True)
        self.page.wait_for_load_state("networkidle")
        time.sleep(1.5) # CRITICAL POM METHODS RULE: Let DOM settle

    def get_product_card_count(self) -> int:
        """Returns the number of visible product cards."""
        return self.product_cards.count()

    def get_product_titles_text(self) -> list[str]:
        """Returns a list of product titles."""
        # Use all_text_contents() for all visible texts, then strip/clean
        titles = self.product_titles.all_text_contents()
        return [title.strip() for title in titles if title.strip()]
