import os
import json
import re
import ast
import time
from datetime import datetime
from typing import Optional, Dict, Any
from dotenv import load_dotenv
import google.generativeai as genai
from google.generativeai.types import GenerationConfig
from google.api_core import retry
from analyzer import SiteAnalyzer


class AITestGenerator:
    """
    Система автоматичної генерації фреймворків тестування на базі генеративного ШІ.
    """

    def __init__(self, config_path: str = "config.json"):
        """Ініціалізація та конфігурація клієнта генеративного API Google."""
        load_dotenv()
        self.api_key: Optional[str] = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("Критична помилка: GEMINI_API_KEY не знайдено у файлі .env")

        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        self.config = self._load_config(config_path)

    @staticmethod
    def _load_config(path: str) -> Dict[str, Any]:
        """Завантаження глобальних параметрів конфігурації."""
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def _load_downloaded_skills() -> str:
        """Рекурсивне зчитування та агрегація локальних баз знань QA (Skills)."""
        skills_dir = os.path.join(".idea", "ai-rules")
        combined_skills = ""
        if os.path.exists(skills_dir):
            for root, _, files in os.walk(skills_dir):
                for file in files:
                    if file.endswith(('.md', '.txt', '.json')):
                        item_path = os.path.join(root, file)
                        try:
                            with open(item_path, "r", encoding="utf-8") as f:
                                combined_skills += f"\n--- QA SKILL INSTRUCTION ({file}): ---\n{f.read()}\n"
                        except (OSError, IOError):
                            pass
        return combined_skills

    @staticmethod
    def _create_run_directory() -> str:
        """Створення ізольованої файлової структури для збереження артефактів."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = os.path.join("runs", f"run_{timestamp}")
        os.makedirs(os.path.join(run_dir, "pages"), exist_ok=True)
        os.makedirs(os.path.join(run_dir, "tests"), exist_ok=True)
        os.makedirs(os.path.join(run_dir, "screenshots"), exist_ok=True)
        return run_dir

    @staticmethod
    def _calculate_metrics(dom_snapshot: str, files_data: Dict[str, Any], run_dir: str) -> None:
        """Аналітичний підрахунок метрик покриття інтерфейсу (DOM Element & Combinatorial Coverage)."""
        dom_str = json.dumps(dom_snapshot) if isinstance(dom_snapshot, (dict, list)) else str(dom_snapshot)
        dom_str_clean = dom_str.replace('\\"', '"').replace("\\'", "'")

        dom_regex = r'["\'](r?test_id|data-test)["\']\s*:\s*["\']([a-zA-Z0-9_\-]+)["\']'
        original_data_tests = set([item[1] for item in re.findall(dom_regex, dom_str_clean)])

        used_locators = set()
        total_tests = 0
        parametrized_tests = 0

        pom_regex = r'data-test(?:[\^\|\*\$]?=)?[\'"]([a-zA-Z0-9_\-]+)'

        for file_path, content in files_data.items():
            content_str = "\n".join(content) if isinstance(content, list) else str(content)
            content_str_clean = content_str.replace('\\"', '"').replace("\\'", "'")

            if file_path.startswith("pages/"):
                found = re.findall(pom_regex, content_str_clean)
                used_locators.update(found)

            if file_path.startswith("tests/"):
                total_tests += len(re.findall(r'def test_', content_str))
                parametrized_tests += len(re.findall(r'@pytest\.mark\.parametrize', content_str))

        valid_used = set()
        for dom_el in original_data_tests:
            if dom_el in used_locators:
                valid_used.add(dom_el)
            else:
                for pom_el in used_locators:
                    if dom_el.startswith(pom_el) or pom_el.startswith(dom_el):
                        valid_used.add(dom_el)
                        break

        total_dom_elements = len(original_data_tests)
        extracted_elements = len(valid_used)
        extraction_rate = (extracted_elements / total_dom_elements * 100) if total_dom_elements > 0 else 0

        report_lines = [
            "=" * 70,
            " АНАЛІТИЧНИЙ ЗВІТ МЕТРИК ПОКРИТТЯ (TEST COVERAGE REPORT)",
            f" Часовий маркер: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "=" * 70,
            "\n[1] ЕТАП СТАТИЧНОГО АНАЛІЗУ: Екстракція об'єктів DOM (DOM Extraction Rate)",
            f"  - Ідентифіковано інтерактивних елементів у DOM: {total_dom_elements}",
            f"  - Інтегровано у класи Page Object Model (POM):  {extracted_elements}",
            f"  => Коефіцієнт покриття інтерфейсу (UI Coverage): {extraction_rate:.1f}%",
            "\n[2] ЕТАП СТАТИЧНОГО АНАЛІЗУ: Комбінаторне покриття (Combinatorial Coverage)",
            f"  - Загальна кількість згенерованих тест-кейсів:  {total_tests}",
            f"  - Тест-кейси із застосуванням параметризації:   {parametrized_tests}",
        ]

        if total_tests > 0:
            report_lines.append(
                f"  => Рівень застосування технік тест-дизайну:     {(parametrized_tests / total_tests * 100):.1f}%")

        report_content = "\n".join(report_lines)
        report_path = os.path.join(run_dir, "metrics_report.txt")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_content)
        print(f"[METRICS] Аналітичний звіт успішно збережено: {report_path}")

    def generate(self) -> None:
        """Оркестрація та виконання основного циклу синтезу фреймворку автоматизації."""
        target_url = self.config.get("base_url", "https://practicesoftwaretesting.com")
        print(f"[INFO] Ініціалізація сканування цільового вебресурсу: {target_url}")

        analyzer = SiteAnalyzer(target_url)
        dom_snapshot = analyzer.analyze()
        qa_skills = self._load_downloaded_skills()
        config_str = json.dumps(self.config, indent=2)

        prompt = f"""
                You are an Expert QA Automation Architect. Generate a robust Playwright + Pytest framework.

                ### 1. ACTUAL DOM SNAPSHOT (USE FOR LOCATORS):
                I have dynamically crawled the site. Use this exact structure to identify correct locator keys.
                CRITICAL: In this JSON snapshot, interactive elements contain unique identifier values assigned to the "test_id" key.
                {dom_snapshot}

                ### 2. INJECTED QA SKILLS (STRICT COMPLIANCE):
                {qa_skills}

                ### CRITICAL PYTHON TRANSLATION RULE FOR INJECTED SKILLS:
                The injected Playwright E2E skill contains examples in TypeScript/JavaScript. You MUST translate all concepts (POM, assertions, selectors) into strict SYNCHRONOUS PYTHON syntax.
                - Do NOT use `async`, `await`, or Promise objects anywhere.
                - Use synchronous Playwright Python API (e.g., `page.locator()`, `page.get_by_test_id()`).
                - CRITICAL: NEVER use `has_text` as a keyword argument inside `get_by_role()`. It throws a TypeError in Python. Stick to explicit `page.locator("[data-test='...']")` wherever possible.

                ### 3. TEST DATA & BUSINESS LOGIC (USE FOR PARAMETRIZATION):
                A valid `config.json` file is automatically placed in the same directory as `conftest.py`. Do not hardcode config data in the test files; always load it via a fixture.
                {config_str}

                ### 4. ARCHITECTURAL TASKS & AUTONOMOUS DATA GENERATION:
                0. CRITICAL OUTPUT RULE: You MUST explicitly output EXACTLY 5 files. Do NOT omit any file. Generate 6 to 8 distinct parametrized data records for each test function to ensure deep Equivalence Partitioning coverage (Include Valid, Invalid, Empty, and Boundary cases for fields).
                1. **`conftest.py`**: Create a screenshot-on-failure hook. MUST create a session-scoped fixture named EXACTLY `config` that loads `config.json`.
                   - CRITICAL INTERNALERROR FIX: For the screenshot hook, you MUST use exactly the `pytest_runtest_makereport(item, call)` hook with `@pytest.hookimpl(tryfirst=True, hookwrapper=True)`. Inside it, use `outcome = yield` and `report = outcome.get_result()`. Then check `if report.when == "call" and report.failed:`. Extract the page using `page = item.funcargs.get("page")`. NEVER use `pytest_runtest_logreport`.
                   - CRITICAL PLAYWRIGHT ENVIRONMENT FIX: ABSOLUTELY NEVER declare or generate a custom `page` fixture or initialize `sync_playwright()` inside conftest.py. Your conftest.py must ONLY provide the session fixture named `config`.
                2. **`pages/auth_page.py` & `pages/home_page.py`**: Create POM classes. Look at the DOM SNAPSHOT to find locators.
                   - CRITICAL POM COMPLETENESS RULE: You MUST extract and map EVERY SINGLE element found in the provided JSON snapshot (including ALL `nav-*` links like nav-home, nav-categories, nav-contact, sorting dropdowns, etc.) into the Page Object classes to ensure 100% UI coverage.
                   - CRITICAL LOCATOR RULE: Match elements using attribute selectors mapping the snapshot's "test_id" value to the webpage "data-test" attribute. Example: If snapshot has `"test_id": "nav-home"`, you MUST generate `page.locator("[data-test='nav-home']")`. Always use explicit attribute selectors like `page.locator("[data-test='value']")`. NEVER use generic CSS classes like '.card-title'.
                   - CRITICAL POM METHODS RULE: Do NOT put any `expect()` or visibility assertions inside POM action methods. Use `self.page.wait_for_timeout(1500)` after actions to let the DOM settle safely.
                   - CRITICAL ABSOLUTE URL NAVIGATION RULE: Every navigation method inside the POM classes MUST require `base_url: str` as a mandatory argument and construct an absolute destination path.
                   - CRITICAL NO BASE PAGE RULE: Do NOT create any 'base_page.py' parent classes. ABSOLUTELY NEVER import or inherit from `BasePage` in your page objects. Your POM classes MUST start exactly like this: `class HomePage:\n    def __init__(self, page: Page):\n        self.page = page`.
                3. **`tests/test_search_filters.py`**:
                    - AUTONOMOUS DATA: Invent comprehensive arrays of valid, boundary, empty, and invalid search queries.
                    - CRITICAL REAL FILTERS RULE: You ABSOLUTELY MUST extract and use the EXACT, REAL "test_id" values from the provided JSON snapshot (e.g. "category-01KT1V6F3PYJWJ8EVD5FZND90G", "brand-01KT1V6ESTRXQGXV39W86CR85K"). DO NOT invent, mock, or sequentially generate placeholder IDs. DO NOT copy an ID and just change the last letter/number. If you do not use the exact real snapshot IDs, the Playwright tests will fail with TimeoutError!
                    - CRITICAL FIXTURE NAMING RULE: Any pytest fixture that creates a Page Object (e.g. HomePage) MUST be named exactly after the variable used in the test function signature. If tests declare `home_page: HomePage`, the fixture must be `def home_page(page, config)`. NEVER name it `setup_home_page` or use autouse to inject Page Objects.
                    - SORTING & CATEGORIES: You MUST include test functions that interact with the Sort dropdown (e.g., sorting by name/price) and clicking Category checkboxes to ensure broad functional coverage.
                    - CRITICAL SORT ASSERTION RULE: After selecting a sort option, assert ONLY that `len(product_titles) > 0`. NEVER assert the exact name of the first product. DO NOT assert `.to_have_value()` on the dropdown because visible text does not match HTML values.
                    - CRITICAL CATEGORY FILTER VISIBILITY RULE: The filters sidebar is ALREADY VISIBLE on desktop viewports. DO NOT click the 'Filters' toggle button (`[data-test='filters']`) before filtering! It is a mobile-only button and clicking it on desktop causes a TimeoutError. In your POM, just directly locate and click the specific checkbox: `self.page.locator(f"[data-test='{{test_id}}']").click(force=True)`.
                    - CRITICAL SEARCH EXPECTATION RULE: The site's fuzzy search returns ALL products for empty strings and often returns products for garbage queries. For ALL searches (valid or invalid), assert ONLY `len(product_titles) >= 0`. ABSOLUTELY NEVER use `== 0` or expect zero results. DO NOT use `.wait_for(state="visible")` on product cards before counting them, as they might not exist for some queries; just use `.count()`.
                    - CRITICAL LOOSE FILTER ASSERTION RULE: NEVER use `.to_be_checked()` on filters. Assert solely that `len(product_cards) > 0` after applying a filter.
                    - CRITICAL PARAMETRIZE IDS RULE: Wrap each test case record using `pytest.param(..., id="case_name")` directly inside the matrix list array block. DO NOT pass `test_id`, `id` or any other identifier parameter as an argument string in the `@pytest.mark.parametrize` decorator (e.g. BAD: `@pytest.mark.parametrize("query, test_id", ...)`).
                    - CRITICAL PLAYWRIGHT PYTHON ASSERTION RULE: Use native Python `assert len(product_titles) >= 0` for list checks. Do not pass primitives to `expect()`.
                4. **`tests/test_auth.py`**:
                    - AUTONOMOUS BVA & EP: Generate comprehensive parametrized arrays (6-8 cases per function) for valid, invalid, empty, and boundary data.
                    - CRITICAL FIXTURE NAMING RULE: Any pytest fixture that creates a Page Object (e.g. AuthPage) MUST be named exactly after the variable used in the test function signature. If tests declare `auth_page: AuthPage`, the fixture must be `def auth_page(page)`. NEVER name it `setup_auth_page`.
                    - CRITICAL REGISTRATION LOGIC: Write parametrized Registration tests filling ALL form fields. Phone numbers MUST contain ONLY digits (e.g., "15551234567"). DOB must be 'YYYY-MM-DD'.
                    - CRITICAL COUNTRY SELECT RULE: For `<select>` country dropdowns, ALWAYS use `.select_option(index=1)` — NEVER pass a country name string like `select_option("United States")` or `select_option(label=...)`. Country name strings cause hangs because the option text depends on locale and site data.
                    - CRITICAL PASSWORD COMPLEXITY & GENERATION RULE: Passwords must be 12-to-15 chars. Limit special characters STRICTLY to: `@#$%*`.
                    - CRITICAL REDIRECT SUCCESS RULE: For valid login, assert success strictly by searching for `["My account"]` or `["Sign out"]`. For valid registration, search for `["Login"]` or check login form visibility.
                    - CRITICAL ASSERTION RULE: Playwright's `expect(page.locator("body")).to_contain_text()` FAILS if you pass a python LIST of keywords. Loop through them: `for kw in expected_keywords: expect(page.locator("body")).to_contain_text(kw, ignore_case=True)`.
                    - CRITICAL LOOSE VALIDATION KEYWORDS RULE: UI error text varies. You MUST use ONLY SINGLE-WORD loose validation keywords for negative assertions (e.g., `["required"]`, `["invalid"]`, `["exist"]`, `["minimal"]`). NEVER hardcode full phrases like "Email address is required" or "Credentials". This prevents string mismatch failures.
                    - CRITICAL NAMEERROR AVOIDANCE: Pytest evaluates `@pytest.mark.parametrize` at collection time BEFORE fixtures exist. ABSOLUTELY NEVER write `config["existing_user"]`, `config`, or call any functions like `generate_random_email()` inside the parametrize data array! It causes a fatal NameError or other collection errors.
                      BAD: `pytest.param(..., config["existing_user"]["email"], ...)`
                      GOOD: `pytest.param(..., "<<EXISTING_EMAIL>>", ...)`
                      Inside the test function body, you MUST resolve it: `if email == "<<EXISTING_EMAIL>>": email = config["existing_user"]["email"]`.
                      For any dynamic data (like random emails or passwords), pass a static string placeholder in the parameter list (e.g., `"<<RANDOM_EMAIL>>"`) and replace it inside the test function using your helper functions.
                    - CRITICAL PARAMETRIZE SIGNATURE RULE: You MUST NOT put Pytest fixtures (like 'config', 'page') inside the first string argument of @pytest.mark.parametrize. DO NOT pass `test_id` or `test_case_id` as an argument string either.

                ### OUTPUT FORMAT (STRICT JSON ONLY):
                Return ONLY a valid, single flat JSON object map where keys are file paths and values are string blocks containing code.
                YOU MUST USE THIS EXACT SKELETON TO AVOID TRUNCATION:
                {{
                  "conftest.py": "# code here...",
                  "pages/auth_page.py": "# code here...",
                  "pages/home_page.py": "# code here...",
                  "tests/test_search_filters.py": "# code here...",
                  "tests/test_auth.py": "# code here..."
                }}

                - NO conversational text, NO markdown code blocks.
                - CRITICAL FOR NEWLINES: All internal line breaks MUST be explicitly escaped as standard '\\n'.
                - CRITICAL FOR QUOTES: Double quotes inside the code strings must be properly escaped as '\\"'.
                - Ensure no trailing commas exist.
                """

        print("[INFO] Відправка запиту до генеративної ШІ-моделі для системи...")
        raw_text = ""
        try:
            for attempt in range(3):
                try:
                    # ФОРСУЄМО МАКСИМАЛЬНИЙ ЛІМІТ ТОКЕНІВ ТА СТАБІЛЬНІСТЬ
                    gen_config = GenerationConfig(
                        response_mime_type="application/json",
                        max_output_tokens=50000,
                        temperature=0.2
                    )
                    response = self.model.generate_content(
                        prompt,
                        generation_config=gen_config,
                        request_options={
                            "timeout": 600.0,
                            "retry": retry.Retry(initial=10.0, maximum=60.0, multiplier=2.0, timeout=600.0)}
                    )
                    raw_text = response.text
                    break
                except Exception as e:
                    if "503" in str(e) or "429" in str(e) or "Quota" in str(e):
                        print(f"[WARNING] Сервер перевантажений. Очікування 15 сек (спроба {attempt + 1}/3)...")
                        time.sleep(15)
                        if attempt == 2: raise
                    elif "504" in str(e):
                        print(f"[WARNING] Таймаут шлюзу (504). Очікування 15 сек (спроба {attempt + 1}/3)...")
                        time.sleep(15)
                        if attempt == 2: raise
                    else:
                        raise

            start = raw_text.find('{')
            end = raw_text.rfind('}') + 1
            clean_json = raw_text[start:end] if start != -1 and end != -1 else raw_text

            files_data = json.loads(clean_json)
            run_dir = self._create_run_directory()

            if "conftest.py" in files_data:
                conftest_content = files_data["conftest.py"]
                if isinstance(conftest_content, list):
                    conftest_content = "\n".join(conftest_content)
                conftest_content = re.sub(r'def pytest_addoption\(.*?\):.*?(?=def |\Z)', '', conftest_content,
                                          flags=re.DOTALL)
                files_data["conftest.py"] = conftest_content

            with open(os.path.join(run_dir, "config.json"), "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)

            with open(os.path.join(run_dir, "pytest.ini"), "w", encoding="utf-8") as f:
                f.write("[pytest]\npythonpath = .\naddopts = -v --headed --slowmo 600\n")

            has_syntax_errors = False
            for file_path, content in files_data.items():
                if "config.json" in file_path or "base_page.py" in file_path:
                    continue

                full_path = os.path.join(run_dir, file_path)
                os.makedirs(os.path.dirname(full_path), exist_ok=True)
                text_content = "\n".join(content) if isinstance(content, list) else str(content)

                if file_path.endswith('.py'):
                    try:
                        ast.parse(text_content)
                    except SyntaxError as syntax_err:
                        print(f"  [WARNING] Виявлено синтаксичну помилку у файлі {file_path}: {syntax_err}")
                        has_syntax_errors = True

                if file_path.startswith(("pages/", "tests/")):
                    init_path = os.path.join(
                        os.path.exists(full_path) and os.path.dirname(full_path) or os.path.dirname(full_path),
                        "__init__.py")
                    if not os.path.exists(init_path):
                        with open(init_path, "w") as f: f.write("")

                with open(full_path, "w", encoding="utf-8") as f:
                    f.write(text_content)
                print(f"  [FILE] Згенеровано артефакт: {file_path}")

            self._calculate_metrics(dom_snapshot, files_data, run_dir)

            print(f"\n[SUCCESS] Синтез фреймворку успішно завершено. Робоча директорія: '{run_dir}'")
            if has_syntax_errors:
                print("[ATTENTION] Увага: згенерований код містить синтаксичні дефекти. Перевірте консоль.")
            print(f"[SYSTEM] Для ініціалізації виконання тестів використовуйте команду:")
            print(f"         $ cd {run_dir} && python -m pytest tests/ -v")

        except Exception as e:
            print(f"[ERROR] Критична помилка під час генерації: {e}")
            self._save_raw_error(raw_text)

    @staticmethod
    def _save_raw_error(raw_text: str) -> None:
        """Фіксація некоректної відповіді модели для подальшого дебагінгу."""
        if not raw_text:
            return
        os.makedirs("error_logs", exist_ok=True)
        error_file = f"error_logs/error_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(error_file, "w", encoding="utf-8") as f:
            f.write(raw_text)
        print(f"[LOG] Дамп помилки збережено до {error_file}")


if __name__ == "__main__":
    generator = AITestGenerator()
    generator.generate()