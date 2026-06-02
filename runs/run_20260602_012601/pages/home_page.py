from playwright.sync_api import Page, Locator

class HomePage:
    def __init__(self, page: Page):
        self.page = page

        # Navigation elements
        self.nav_documentation_link = page.get_by_role("link", name="Documentation")
        self.nav_testing_guide_button = page.get_by_role("button", name="Testing Guide")
        self.nav_bug_hunting_button = page.get_by_role("button", name="Bug Hunting")
        self.nav_home = page.locator("[data-test='nav-home']")
        self.nav_categories_button = page.locator("[data-test='nav-categories']")
        self.nav_hand_tools = page.locator("[data-test='nav-hand-tools']")
        self.nav_power_tools = page.locator("[data-test='nav-power-tools']")
        self.nav_other = page.locator("[data-test='nav-other']")
        self.nav_special_tools = page.locator("[data-test='nav-special-tools']")
        self.nav_rentals = page.locator("[data-test='nav-rentals']")
        self.nav_contact = page.locator("[data-test='nav-contact']")
        self.nav_sign_in = page.locator("[data-test='nav-sign-in']")

        # Language selection
        self.language_select = page.locator("[data-test='language-select']")
        self.lang_de = page.locator("[data-test='lang-de']")
        self.lang_el = page.locator("[data-test='lang-el']")
        self.lang_en = page.locator("[data-test='lang-en']")
        self.lang_es = page.locator("[data-test='lang-es']")
        self.lang_fr = page.locator("[data-test='lang-fr']")
        self.lang_nl = page.locator("[data-test='lang-nl']")
        self.lang_tr = page.locator("[data-test='lang-tr']")

        # Filters and Search
        self.filters_button = page.locator("[data-test='filters']") # Mobile only, do not click on desktop
        self.sort_dropdown = page.locator("[data-test='sort']")
        self.search_query_input = page.locator("[data-test='search-query']")
        self.search_reset_button = page.locator("[data-test='search-reset']")
        self.search_submit_button = page.locator("[data-test='search-submit']")

        # Category filters (example locators, all should be mapped)
        self.category_hand_tools_checkbox = page.locator("[data-test='category-01KT2K7G9CHWD00ZGP85BRN5NM']")
        self.category_power_tools_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4M6']")
        self.category_other_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4M7']")
        self.category_special_tools_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4M8']")
        self.category_drills_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4M9']")
        self.category_saws_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MA']")
        self.category_grinders_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MB']")
        self.category_wrenches_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MC']")
        self.category_hammers_checkbox = page.locator("[data-test='category-01KT2K7G9CHWD00ZGP85BRN5NN']")
        self.category_pliers_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MD']")
        self.category_screwdrivers_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4ME']")
        self.category_measuring_tools_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MF']")
        self.category_cutting_tools_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MG']")
        self.category_garden_tools_checkbox = page.locator("[data-test='category-01KT2K7G9CHWD00ZGP85BRN5NP']")
        self.category_safety_equipment_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MH']")
        self.category_automotive_tools_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MJ']")
        self.category_woodworking_tools_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MK']")
        self.category_electrical_tools_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MM']")
        self.category_plumbing_tools_checkbox = page.locator("[data-test='category-01KT2K7G9NMP1APXPB5R25E4MN']")

        # Brand filters
        self.brand_brand_a_checkbox = page.locator("[data-test='brand-01KT2K7FZNK5K2J0JB2AWE0SEN']")
        self.brand_brand_b_checkbox = page.locator("[data-test='brand-01KT2K7FZNK5K2J0JB2AWE0SEP']")

        # Other filters
        self.eco_friendly_filter_checkbox = page.locator("[data-test='eco-friendly-filter']")

        # Product listings
        self.product_cards = page.locator("[data-test^='product-']")
        self.compare_buttons = page.locator("[data-test='compare-btn']")

        # Pagination
        self.pagination_prev = page.locator("[data-test='pagination-prev']")
        self.pagination_next = page.locator("[data-test='pagination-next']")

        # Footer links
        self.github_repo_link = page.get_by_role("link", name="GitHub repo")
        self.privacy_policy_link = page.get_by_role("link", name="Privacy Policy")
        self.barn_images_link = page.get_by_role("link", name="Barn Images")
        self.unsplash_link = page.get_by_role("link", name="Unsplash")

        # Chat toggle
        self.chat_toggle = page.locator("[data-test='chat-toggle']")

    def goto(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/")
        self.page.wait_for_timeout(1500)

    def select_sort_option(self, option_text: str) -> None:
        self.sort_dropdown.select_option(label=option_text)
        self.page.wait_for_timeout(1500)

    def apply_category_filter(self, category_test_id: str) -> None:
        # CRITICAL: Do not click filters_button on desktop, directly click checkbox
        self.page.locator(f"[data-test='{category_test_id}']").click(force=True)
        self.page.wait_for_timeout(1500)

    def apply_brand_filter(self, brand_test_id: str) -> None:
        self.page.locator(f"[data-test='{brand_test_id}']").click(force=True)
        self.page.wait_for_timeout(1500)

    def toggle_eco_friendly_filter(self) -> None:
        self.eco_friendly_filter_checkbox.click(force=True)
        self.page.wait_for_timeout(1500)

    def search_for_product(self, query: str) -> None:
        self.search_query_input.fill(query)
        self.search_submit_button.click()
        self.page.wait_for_timeout(1500)

    def get_product_cards_count(self) -> int:
        # CRITICAL: Do not wait for visibility, just count existing elements
        return self.product_cards.count()
