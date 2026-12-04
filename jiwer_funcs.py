"""مولّد تلقائياً — مكتبة jiwer لـ APL.

مكتبة jiwer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jiwer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JIWER_FUNCS = {
    "جيوير_اليجنمينت_فيسواليز_اليجنمينت": "jiwer.alignment.visualize_alignment",
    "جيوير_اليجنمينت_فيسواليز_خطأ_كاونتس": "jiwer.alignment.visualize_error_counts",
    "جيوير_اليجنمينت_كوليكت_خطأ_كاونتس": "jiwer.alignment.collect_error_counts",
    "جيوير_بروسيس_اليجنمينت_مقطع": "jiwer.process.AlignmentChunk",
    "جيوير_بروسيس_بروسيس_تشاراكتيرس": "jiwer.process.process_characters",
    "جيوير_بروسيس_بروسيس_كلمات": "jiwer.process.process_words",
    "جيوير_بروسيس_تشاراكتير_اوتبوت": "jiwer.process.CharacterOutput",
    "جيوير_بروسيس_كلمة_اوتبوت": "jiwer.process.WordOutput",
    "جيوير_ترانسفورمس_أساس_احذف_ترانسفورم": "jiwer.transforms.BaseRemoveTransform",
    "جيوير_ترانسفورمس_أساس_احذف_ترانسفورم_بروسيس_قائمة": "jiwer.transforms.BaseRemoveTransform.process_list",
    "جيوير_ترانسفورمس_أساس_احذف_ترانسفورم_بروسيس_نص": "jiwer.transforms.BaseRemoveTransform.process_string",
    "جيوير_ترانسفورمس_إلى_لوير_كاس": "jiwer.transforms.ToLowerCase",
    "جيوير_ترانسفورمس_إلى_لوير_كاس_بروسيس_نص": "jiwer.transforms.ToLowerCase.process_string",
    "جيوير_ترانسفورمس_إلى_وبير_كاس": "jiwer.transforms.ToUpperCase",
    "جيوير_ترانسفورمس_إلى_وبير_كاس_بروسيس_نص": "jiwer.transforms.ToUpperCase.process_string",
    "جيوير_ترانسفورمس_احذف_بونكتواتيون": "jiwer.transforms.RemovePunctuation",
    "جيوير_ترانسفورمس_احذف_سبيسيفيك_كلمات": "jiwer.transforms.RemoveSpecificWords",
    "جيوير_ترانسفورمس_احذف_كالدي_نون_كلمات": "jiwer.transforms.RemoveKaldiNonWords",
    "جيوير_ترانسفورمس_احذف_كالدي_نون_كلمات_بروسيس_نص": "jiwer.transforms.RemoveKaldiNonWords.process_string",
    "جيوير_ترانسفورمس_احذف_مولتيبل_سباسيس": "jiwer.transforms.RemoveMultipleSpaces",
    "جيوير_ترانسفورمس_احذف_مولتيبل_سباسيس_بروسيس_قائمة": "jiwer.transforms.RemoveMultipleSpaces.process_list",
    "جيوير_ترانسفورمس_احذف_مولتيبل_سباسيس_بروسيس_نص": "jiwer.transforms.RemoveMultipleSpaces.process_string",
    "جيوير_ترانسفورمس_احذف_وهيت_سباك": "jiwer.transforms.RemoveWhiteSpace",
    "جيوير_ترانسفورمس_احذف_يمبتي_سترينجس": "jiwer.transforms.RemoveEmptyStrings",
    "جيوير_ترانسفورمس_احذف_يمبتي_سترينجس_بروسيس_قائمة": "jiwer.transforms.RemoveEmptyStrings.process_list",
    "جيوير_ترانسفورمس_احذف_يمبتي_سترينجس_بروسيس_نص": "jiwer.transforms.RemoveEmptyStrings.process_string",
    "جيوير_ترانسفورمس_ريدوك_إلى_سينجل_سينتينك": "jiwer.transforms.ReduceToSingleSentence",
    "جيوير_ترانسفورمس_ريدوك_إلى_سينجل_سينتينك_بروسيس_قائمة": "jiwer.transforms.ReduceToSingleSentence.process_list",
    "جيوير_ترانسفورمس_ريدوك_إلى_سينجل_سينتينك_بروسيس_نص": "jiwer.transforms.ReduceToSingleSentence.process_string",
    "جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_تشارس": "jiwer.transforms.ReduceToListOfListOfChars",
    "جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_تشارس_بروسيس_قائمة": "jiwer.transforms.ReduceToListOfListOfChars.process_list",
    "جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_تشارس_بروسيس_نص": "jiwer.transforms.ReduceToListOfListOfChars.process_string",
    "جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_كلمات": "jiwer.transforms.ReduceToListOfListOfWords",
    "جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_كلمات_بروسيس_قائمة": "jiwer.transforms.ReduceToListOfListOfWords.process_list",
    "جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_كلمات_بروسيس_نص": "jiwer.transforms.ReduceToListOfListOfWords.process_string",
    "جيوير_ترانسفورمس_ستريب": "jiwer.transforms.Strip",
    "جيوير_ترانسفورمس_ستريب_بروسيس_نص": "jiwer.transforms.Strip.process_string",
    "جيوير_ترانسفورمس_سوبستيتوت_ريجيكسيس": "jiwer.transforms.SubstituteRegexes",
    "جيوير_ترانسفورمس_سوبستيتوت_ريجيكسيس_بروسيس_نص": "jiwer.transforms.SubstituteRegexes.process_string",
    "جيوير_ترانسفورمس_سوبستيتوت_كلمات": "jiwer.transforms.SubstituteWords",
    "جيوير_ترانسفورمس_سوبستيتوت_كلمات_بروسيس_نص": "jiwer.transforms.SubstituteWords.process_string",
    "جيوير_ترانسفورمس_كومبوس": "jiwer.transforms.Compose",
    "جيوير_ترانسفورمس_مجرد_ترانسفورم": "jiwer.transforms.AbstractTransform",
    "جيوير_ترانسفورمس_مجرد_ترانسفورم_بروسيس_قائمة": "jiwer.transforms.AbstractTransform.process_list",
    "جيوير_ترانسفورمس_مجرد_ترانسفورم_بروسيس_نص": "jiwer.transforms.AbstractTransform.process_string",
    "جيوير_ترانسفورمس_يكسباند_كومون_ينجليش_كونتراكتيونس": "jiwer.transforms.ExpandCommonEnglishContractions",
    "جيوير_ترانسفورمس_يكسباند_كومون_ينجليش_كونتراكتيونس_بروسيس_نص": "jiwer.transforms.ExpandCommonEnglishContractions.process_string",
    "جيوير_ميسوريس_سير": "jiwer.measures.cer",
    "جيوير_ميسوريس_مير": "jiwer.measures.mer",
    "جيوير_ميسوريس_ويب": "jiwer.measures.wip",
    "جيوير_ميسوريس_وير": "jiwer.measures.wer",
    "جيوير_ميسوريس_ويل": "jiwer.measures.wil",
}

JIWER_CONSTS = {
}

IMPORT_MODULES = ['jiwer', 'jiwer.alignment', 'jiwer.measures', 'jiwer.process', 'jiwer.transforms']
IMPORT_CHECK = r"(?<![\w.])(?:jiwer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JIWER_HELP = [
    "# jiwer - مكتبة jiwer للغة APL",
]

_JIWER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jiwer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JIWER_CONSTS:
        return JIWER_CONSTS[word]
    if word in JIWER_FUNCS:
        return JIWER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JIWER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JIWER_TOKEN.sub(_jiwer_replace, text)
