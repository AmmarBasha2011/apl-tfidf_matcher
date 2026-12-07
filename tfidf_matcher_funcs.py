"""مولّد تلقائياً — مكتبة tfidf_matcher لـ APL.

مكتبة test للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية test، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TFIDF_MATCHER_FUNCS = {
    "تيست_تيست_ايس_تيست": "test.test_aes.test",
    "تيست_تيست_باسيك_تيست": "test.test_basic.test",
    "تيست_تيست_باسيك_تيست_ستاتيك": "test.test_basic.test_static",
    "تيست_تيست_ثريد_سافيتي_تيست_ايس": "test.test_thread_safety.test_aes",
    "تيست_تيست_ثريد_سافيتي_تيست_يسيس": "test.test_thread_safety.test_ecies",
    "تيست_تيست_ثريد_سافيتي_تيست_يك_باسيك": "test.test_thread_safety.test_ecc_basic",
    "تيست_تيست_ثريد_سافيتي_تيست_يكدسا": "test.test_thread_safety.test_ecdsa",
    "تيست_تيست_ثريد_سافيتي_تيست_يكده": "test.test_thread_safety.test_ecdh",
    "تيست_تيست_ماتشير_تيست_ماتشير": "test.test_matcher.TestMatcher",
    "تيست_تيست_ماتشير_تيست_ماتشير_تيست_ماتشير_اوتبوت_شاب": "test.test_matcher.TestMatcher.test_matcher_output_shape",
    "تيست_تيست_ماتشير_تيست_ماتشير_تيست_ماتشير_اوتبوتس_فاوند_ين_لوكوب": "test.test_matcher.TestMatcher.test_matcher_outputs_found_in_lookup",
    "تيست_تيست_ماتشير_تيست_ماتشير_تيست_ماتشير_اوتبوتس_فاوند_ين_وريجينال": "test.test_matcher.TestMatcher.test_matcher_outputs_found_in_original",
    "تيست_تيست_ماتشير_تيست_ماتشير_تيست_ماتشير_سكوريس_نورماليزيد": "test.test_matcher.TestMatcher.test_matcher_scores_normalized",
    "تيست_تيست_نجرامس_تيست_نجرامس": "test.test_ngrams.TestNgrams",
    "تيست_تيست_نجرامس_تيست_نجرامس_تيست_نجرام_طول": "test.test_ngrams.TestNgrams.test_ngram_length",
    "تيست_تيست_نجرامس_تيست_نجرامس_تيست_نجرام_عدد": "test.test_ngrams.TestNgrams.test_ngram_count",
    "تيست_تيست_ينستاليد_تيست_تابليو": "test.test_installed.test_tableau",
    "تيست_تيست_ينستاليد_تيست_كارتوكولورس": "test.test_installed.test_cartocolors",
    "تيست_تيست_ينستاليد_تيست_كموسين": "test.test_installed.test_cmocean",
    "تيست_تيست_ينستاليد_تيست_كوبيهيليكس": "test.test_installed.test_cubehelix",
    "تيست_تيست_ينستاليد_تيست_كولوربريوير": "test.test_installed.test_colorbrewer",
    "تيست_تيست_ينستاليد_تيست_ماتبلوتليب": "test.test_installed.test_matplotlib",
    "تيست_تيست_ينستاليد_تيست_ميكارتا": "test.test_installed.test_mycarta",
    "تيست_تيست_ينستاليد_تيست_ويس_انديرسون": "test.test_installed.test_wes_anderson",
    "تيست_كونف_باراليليز": "test.conf.parallelize",
}

TFIDF_MATCHER_CONSTS = {
}

IMPORT_MODULES = ['test', 'test.conf', 'test.test_aes', 'test.test_basic', 'test.test_installed', 'test.test_matcher', 'test.test_ngrams', 'test.test_thread_safety']
IMPORT_CHECK = r"(?<![\w.])(?:test)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TFIDF_MATCHER_HELP = [
    "# tfidf_matcher - مكتبة test للغة APL",
]

_TFIDF_MATCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tfidf_matcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TFIDF_MATCHER_CONSTS:
        return TFIDF_MATCHER_CONSTS[word]
    if word in TFIDF_MATCHER_FUNCS:
        return TFIDF_MATCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TFIDF_MATCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TFIDF_MATCHER_TOKEN.sub(_tfidf_matcher_replace, text)
