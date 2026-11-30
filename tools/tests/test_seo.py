import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_articles as ba


def write_article(folder, lang, extra=''):
    path = Path(folder) / ('%s.md' % lang)
    path.write_text('---\ntitle: Titre\ndate: 2026-01-02\nsummary: Résumé affiché sur la page.\n%s---\n\nTexte.\n' % extra, encoding='utf-8')
    return path


class SeoFieldsTests(unittest.TestCase):
    def test_description_and_seo_title_fall_back_to_visible_fields(self):
        with tempfile.TemporaryDirectory() as d:
            a = ba.load_article('demo', 'fr', write_article(d, 'fr'))
            self.assertEqual(a.description, a.summary)
            self.assertEqual(ba.article_head_title(a), 'Titre — Or3L')
            b = ba.load_article('demo', 'fr', write_article(d, 'fr', 'seo_title: Court\ndescription: Pour les moteurs.\n'))
            self.assertEqual(b.summary, 'Résumé affiché sur la page.')
            self.assertEqual(b.description, 'Pour les moteurs.')
            self.assertEqual(ba.article_head_title(b), 'Court — Or3L')

    def test_seo_warnings_flag_lengths_outside_recommended_range(self):
        ok_desc = 'x' * ba.DESC_MIN
        self.assertEqual(ba.seo_warnings('p', 't' * ba.TITLE_MAX, ok_desc), [])
        self.assertEqual(len(ba.seo_warnings('p', 't' * (ba.TITLE_MAX + 1), ok_desc)), 1)
        self.assertEqual(len(ba.seo_warnings('p', 't', 'x' * (ba.DESC_MIN - 1))), 1)
        self.assertEqual(len(ba.seo_warnings('p', 't', 'x' * (ba.DESC_MAX + 1))), 1)


class GeneratedSeoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.by_lang, _, _ = ba.collect()
        for lang in cls.by_lang:
            for a in cls.by_lang[lang].values():
                ba.render_body(a)
        cls.lists = {lang: sorted(cls.by_lang[lang].values(), key=lambda x: (x.date, x.key), reverse=True) for lang in cls.by_lang}

    def test_sitemap_entries_declare_x_default_on_french_version(self):
        block = ba.sitemap_block(self.by_lang, self.lists)
        for url in re.findall(r'<url>.*?</url>', block, re.S):
            fr = re.search(r'hreflang="fr" href="([^"]+)"', url)
            if fr:
                self.assertIn('hreflang="x-default" href="%s"' % fr.group(1), url)

    def test_sitemap_omits_x_default_without_translation(self):
        a = self.lists['fr'][0]
        block = ba.sitemap_block({'fr': {a.key: a}, 'en': {}}, {'fr': [a], 'en': []})
        entry = [u for u in re.findall(r'<url>.*?</url>', block, re.S) if a.out in u][0]
        self.assertNotIn('hreflang', entry)

    def test_article_json_ld_has_breadcrumb_and_shared_author(self):
        for lang in ('fr', 'en'):
            for a in self.lists[lang]:
                with self.subTest(article=a.out):
                    page = ba.article_page(a, self.by_lang, self.lists)
                    data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S).group(1))
                    post, crumbs = data['@graph']
                    self.assertEqual(post['author']['@id'], ba.PERSON_ID)
                    self.assertEqual(post['description'], a.description)
                    self.assertEqual(crumbs['itemListElement'][0]['item'], ba.page_url(ba.L[lang]['home']))
                    self.assertEqual(crumbs['itemListElement'][-1]['item'], '%s/%s' % (ba.SITE, a.out))


if __name__ == '__main__':
    unittest.main()
