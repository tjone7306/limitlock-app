"""Structure and link checks for the static support pages.

Run from the repo root:  python3 -B -m unittest discover -s tests
Stdlib only, no network.
"""
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = sorted(ROOT.glob("*.html"))
REQUIRED = {"index.html", "privacy-policy.html", "support.html"}
CONTACT = "timjones+limitlock@mail.grokbot.com"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "source", "track", "wbr"}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.source = path.read_text(encoding="utf-8")
        self.stack, self.errors, self.tags, self.text = [], [], [], {}
        self.feed(self.source)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"line {self.getpos()[0]}: unexpected </{tag}>")
        else:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack:
            self.text[self.stack[-1]] = self.text.get(self.stack[-1], "") + data

    def attrs(self, tag):
        return [a for t, a in self.tags if t == tag]

    def links(self):
        return [a.get("href", "") for a in self.attrs("a")]


class PageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {p.name: Page(p) for p in PAGES}

    def each(self):
        for name, page in self.pages.items():
            with self.subTest(page=name):
                yield name, page

    def test_expected_pages_exist(self):
        self.assertLessEqual(REQUIRED, set(self.pages))

    def test_tags_are_balanced(self):
        for _, page in self.each():
            self.assertEqual(page.errors, [])
            self.assertEqual(page.stack, [])

    def test_document_basics(self):
        for _, page in self.each():
            self.assertTrue(page.source.lstrip().lower().startswith("<!doctype html>"))
            self.assertEqual(page.attrs("html")[0].get("lang"), "en")
            metas = page.attrs("meta")
            self.assertIn("utf-8", [m.get("charset", "").lower() for m in metas])
            self.assertIn("viewport", [m.get("name") for m in metas])
            self.assertIn("LimitLock", page.text.get("title", ""))
            self.assertEqual(len(page.attrs("h1")), 1)

    def test_relative_links_resolve(self):
        for _, page in self.each():
            for href in page.links():
                if re.match(r"(https?:|mailto:|#)", href):
                    continue
                self.assertTrue((ROOT / href.split("#")[0]).is_file(), href)

    def test_pages_link_to_each_other(self):
        self.assertIn("support.html", self.pages["privacy-policy.html"].links())
        self.assertIn("privacy-policy.html", self.pages["support.html"].links())
        for target in ("support.html", "privacy-policy.html"):
            self.assertIn(target, self.pages["index.html"].links())

    def test_contact_address_is_consistent(self):
        for name in ("support.html", "privacy-policy.html"):
            with self.subTest(page=name):
                mail = [h for h in self.pages[name].links() if h.startswith("mailto:")]
                self.assertEqual(mail, ["mailto:" + CONTACT])
        for _, page in self.each():
            found = set(re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", page.source))
            self.assertLessEqual(found, {CONTACT})

    def test_site_loads_nothing_from_other_hosts(self):
        for _, page in self.each():
            self.assertEqual(page.attrs("script"), [])
            for tag, attrs in page.tags:
                if tag != "a":
                    for value in (attrs.get("src"), attrs.get("href")):
                        self.assertNotRegex(value or "", r"^(https?:)?//")
            self.assertNotRegex(page.source, r"@import|url\(")

    def test_privacy_policy_has_date_and_contact_section(self):
        source = self.pages["privacy-policy.html"].source
        self.assertRegex(source, r"Effective date: \w+ \d{1,2}, \d{4}")
        self.assertIn("<h2>Contact</h2>", source)


if __name__ == "__main__":
    unittest.main()
