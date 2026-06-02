import re
import time
import json
from typing import List, Dict, Any, Optional
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError, Page


class SiteAnalyzer:
    """Модуль для динамічного сканування DOM-дерева SPA-додатків."""

    def __init__(self, base_url: str):
        self.base_url: str = base_url
        self.spa_ready_selector: str = "input, button, form, a, select, [data-test]"
        self.login_re = re.compile(r"login|auth/login|sign-in", re.IGNORECASE)
        self.register_re = re.compile(r"register|auth/register|signup", re.IGNORECASE)

    @staticmethod
    def _wait_for_spa_ready(page: Page) -> None:
        try:
            page.wait_for_selector("input, button, form, a, select, [data-test]", timeout=12000)
        except PlaywrightTimeoutError:
            pass
        time.sleep(2.5)

    @staticmethod
    def _extract_elements(page: Page) -> List[Dict[str, Any]]:
        js_code = """() => {
            const interactives = document.querySelectorAll('input, button, a, select, form');
            let result = [];
            interactives.forEach(el => {
                let obj = {
                    tag: el.tagName.toLowerCase(),
                    text: el.innerText ? el.innerText.trim().substring(0, 50) : null,
                    placeholder: el.placeholder || null,
                    href: el.getAttribute('href') || null,
                    test_id: el.getAttribute('data-test') || null
                };
                Object.keys(obj).forEach(key => obj[key] === null && delete obj[key]);
                if(Object.keys(obj).length > 1) result.push(obj);
            });
            return result;
        }"""
        return page.evaluate(js_code)

    def analyze(self) -> str:
        site_structure = {"home_page": [], "login_page": [], "register_page": []}
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-gpu"])
            page = browser.new_page()
            try:
                page.goto(self.base_url, wait_until="domcontentloaded", timeout=25000)
                self._wait_for_spa_ready(page)
                site_structure["home_page"] = self._extract_elements(page)

                login_url = self._find_link(site_structure["home_page"], self.login_re)
                if login_url:
                    page.goto(login_url, wait_until="domcontentloaded", timeout=20000)
                    self._wait_for_spa_ready(page)
                    site_structure["login_page"] = self._extract_elements(page)

                    register_url = self._find_link(site_structure["login_page"], self.register_re)
                    if register_url:
                        page.goto(register_url, wait_until="domcontentloaded", timeout=20000)
                        self._wait_for_spa_ready(page)
                        site_structure["register_page"] = self._extract_elements(page)
            except Exception as e:
                print(f"[-] Помилка аналізу: {e}")
            finally:
                browser.close()
        return json.dumps(site_structure, indent=2)

    def _find_link(self, elements: List[Dict[str, Any]], pattern: re.Pattern) -> Optional[str]:
        for el in elements:
            href = el.get("href", "")
            text = el.get("text", "")
            if href and pattern.search(f"{href} {text}"):
                return urljoin(self.base_url, href)
        return None