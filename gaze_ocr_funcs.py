"""مولّد تلقائياً — مكتبة gaze_ocr لـ APL.

مكتبة gaze_ocr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gaze_ocr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GAZE_OCR_FUNCS = {
    "جاز_وكر_ي_تراكينج_ي_تراكير": "gaze_ocr.eye_tracking.EyeTracker",
    "جاز_وكر_ي_تراكينج_ي_تراكير_برينت_جاز_بوينت": "gaze_ocr.eye_tracking.EyeTracker.print_gaze_point",
    "جاز_وكر_ي_تراكينج_ي_تراكير_جلب_جاز_بوينت": "gaze_ocr.eye_tracking.EyeTracker.get_gaze_point",
    "جاز_وكر_ي_تراكينج_ي_تراكير_جلب_جاز_بوينت_ور_افتراضي": "gaze_ocr.eye_tracking.EyeTracker.get_gaze_point_or_default",
    "جاز_وكر_ي_تراكينج_ي_تراكير_جلب_رأس_بوسيتيون_ور_افتراضي": "gaze_ocr.eye_tracking.EyeTracker.get_head_position_or_default",
    "جاز_وكر_ي_تراكينج_ي_تراكير_جلب_رأس_روتاتيون_ور_افتراضي": "gaze_ocr.eye_tracking.EyeTracker.get_head_rotation_or_default",
    "جاز_وكر_ي_تراكينج_ي_تراكير_جلب_كونيكتيد_ينستانك": "gaze_ocr.eye_tracking.EyeTracker.get_connected_instance",
    "جاز_وكر_ي_تراكينج_ي_تراكير_جلب_مونيتور_حجم": "gaze_ocr.eye_tracking.EyeTracker.get_monitor_size",
    "جاز_وكر_ي_تراكينج_ي_تراكير_ديسكونيكت": "gaze_ocr.eye_tracking.EyeTracker.disconnect",
    "جاز_وكر_ي_تراكينج_ي_تراكير_كونيكت": "gaze_ocr.eye_tracking.EyeTracker.connect",
    "جاز_وكر_ي_تراكينج_ي_تراكير_موف_إلى_جاز_بوينت": "gaze_ocr.eye_tracking.EyeTracker.move_to_gaze_point",
    "جاز_وكر_ي_تراكينج_ي_تراكير_نوع_جاز_بوينت": "gaze_ocr.eye_tracking.EyeTracker.type_gaze_point",
    "جاز_وكر_ي_تراكينج_ي_تراكير_يملك_جاز_بوينت": "gaze_ocr.eye_tracking.EyeTracker.has_gaze_point",
}

GAZE_OCR_CONSTS = {
}

IMPORT_MODULES = ['gaze_ocr', 'gaze_ocr.eye_tracking']
IMPORT_CHECK = r"(?<![\w.])(?:gaze_ocr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GAZE_OCR_HELP = [
    "# gaze_ocr - مكتبة gaze_ocr للغة APL",
]

_GAZE_OCR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gaze_ocr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GAZE_OCR_CONSTS:
        return GAZE_OCR_CONSTS[word]
    if word in GAZE_OCR_FUNCS:
        return GAZE_OCR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GAZE_OCR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GAZE_OCR_TOKEN.sub(_gaze_ocr_replace, text)
