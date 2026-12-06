"""مولّد تلقائياً — مكتبة gsheets لـ APL.

مكتبة gsheets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gsheets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GSHEETS_FUNCS = {
    "جشيتس_ابي_شيتس": "gsheets.api.Sheets",
    "جشيتس_ابي_شيتس_تيتليس": "gsheets.api.Sheets.titles",
    "جشيتس_ابي_شيتس_جد": "gsheets.api.Sheets.find",
    "جشيتس_ابي_شيتس_جلب": "gsheets.api.Sheets.get",
    "جشيتس_ابي_شيتس_فروم_ديفيلوبير_مفتاح": "gsheets.api.Sheets.from_developer_key",
    "جشيتس_ابي_شيتس_فروم_فيليس": "gsheets.api.Sheets.from_files",
    "جشيتس_ابي_شيتس_فيندال": "gsheets.api.Sheets.findall",
    "جشيتس_ابي_شيتس_يتيرفيليس": "gsheets.api.Sheets.iterfiles",
    "جشيتس_ابي_شيتس_يدس": "gsheets.api.Sheets.ids",
    "جشيتس_باكيند_بويلد_سيرفيك": "gsheets.backend.build_service",
    "جشيتس_باكيند_سبريدشيت": "gsheets.backend.spreadsheet",
    "جشيتس_باكيند_قيم": "gsheets.backend.values",
    "جشيتس_باكيند_كوت": "gsheets.backend.quote",
    "جشيتس_باكيند_يتيرفيليس": "gsheets.backend.iterfiles",
    "جشيتس_تولس_جمّع_قاموس": "gsheets.tools.group_dict",
    "جشيتس_تولس_دوكتيمبلات": "gsheets.tools.doctemplate",
    "جشيتس_تولس_قائمة_عرض": "gsheets.tools.list_view",
    "جشيتس_تولس_لازيبروبيرتي": "gsheets.tools.lazyproperty",
    "جشيتس_تولس_ونيكويد": "gsheets.tools.uniqued",
    "جشيتس_تولس_يفال_ساورك": "gsheets.tools.eval_source",
    "جشيتس_كورديناتيس_أساس_26": "gsheets.coordinates.base26",
    "جشيتس_كورديناتيس_أساس_26_صحيح": "gsheets.coordinates.base26int",
    "جشيتس_كورديناتيس_إيقاف_رو": "gsheets.coordinates.StopRow",
    "جشيتس_كورديناتيس_إيقاف_سيل": "gsheets.coordinates.StopCell",
    "جشيتس_كورديناتيس_إيقاف_كول": "gsheets.coordinates.StopCol",
    "جشيتس_كورديناتيس_بدء_رو": "gsheets.coordinates.StartRow",
    "جشيتس_كورديناتيس_بدء_رو_إيقاف_رو": "gsheets.coordinates.StartRowStopRow",
    "جشيتس_كورديناتيس_بدء_رو_إيقاف_سيل": "gsheets.coordinates.StartRowStopCell",
    "جشيتس_كورديناتيس_بدء_رو_إيقاف_كول": "gsheets.coordinates.StartRowStopCol",
    "جشيتس_كورديناتيس_بدء_سيل": "gsheets.coordinates.StartCell",
    "جشيتس_كورديناتيس_بدء_سيل_إيقاف_رو": "gsheets.coordinates.StartCellStopRow",
    "جشيتس_كورديناتيس_بدء_سيل_إيقاف_سيل": "gsheets.coordinates.StartCellStopCell",
    "جشيتس_كورديناتيس_بدء_سيل_إيقاف_كول": "gsheets.coordinates.StartCellStopCol",
    "جشيتس_كورديناتيس_بدء_كول": "gsheets.coordinates.StartCol",
    "جشيتس_كورديناتيس_بدء_كول_إيقاف_رو": "gsheets.coordinates.StartColStopRow",
    "جشيتس_كورديناتيس_بدء_كول_إيقاف_سيل": "gsheets.coordinates.StartColStopCell",
    "جشيتس_كورديناتيس_بدء_كول_إيقاف_كول": "gsheets.coordinates.StartColStopCol",
    "جشيتس_كورديناتيس_داوبل_شريحة": "gsheets.coordinates.DoubleSlice",
    "جشيتس_كورديناتيس_داوبل_شريحة_فروم_شريحة": "gsheets.coordinates.DoubleSlice.from_slice",
    "جشيتس_كورديناتيس_رو": "gsheets.coordinates.Row",
    "جشيتس_كورديناتيس_سيل": "gsheets.coordinates.Cell",
    "جشيتس_كورديناتيس_سيلس": "gsheets.coordinates.Cells",
    "جشيتس_كورديناتيس_شريحة": "gsheets.coordinates.Slice",
    "جشيتس_كورديناتيس_شريحة_فروم_شريحة": "gsheets.coordinates.Slice.from_slice",
    "جشيتس_كورديناتيس_كورديناتيس": "gsheets.coordinates.Coordinates",
    "جشيتس_كورديناتيس_كورديناتيس_فروم_نص": "gsheets.coordinates.Coordinates.from_string",
    "جشيتس_كورديناتيس_كول": "gsheets.coordinates.Col",
    "جشيتس_كورديناتيس_يمبتي": "gsheets.coordinates.Empty",
    "جشيتس_موديلس_سبريد_شيت": "gsheets.models.SpreadSheet",
    "جشيتس_موديلس_سبريد_شيت_إلى_كسف": "gsheets.models.SpreadSheet.to_csv",
    "جشيتس_موديلس_سبريد_شيت_جد": "gsheets.models.SpreadSheet.find",
    "جشيتس_موديلس_سبريد_شيت_جلب": "gsheets.models.SpreadSheet.get",
    "جشيتس_موديلس_سبريد_شيت_فيندال": "gsheets.models.SpreadSheet.findall",
    "جشيتس_موديلس_سبريد_شيت_قيم": "gsheets.models.SpreadSheet.values",
    "جشيتس_موديلس_شيتس_عرض": "gsheets.models.SheetsView",
    "جشيتس_موديلس_شيتس_عرض_تيتليس": "gsheets.models.SheetsView.titles",
    "جشيتس_موديلس_شيتس_عرض_يدس": "gsheets.models.SheetsView.ids",
    "جشيتس_موديلس_ورك_شيت": "gsheets.models.WorkSheet",
    "جشيتس_موديلس_ورك_شيت_إلى_فرام": "gsheets.models.WorkSheet.to_frame",
    "جشيتس_موديلس_ورك_شيت_إلى_كسف": "gsheets.models.WorkSheet.to_csv",
    "جشيتس_موديلس_ورك_شيت_عند": "gsheets.models.WorkSheet.at",
    "جشيتس_موديلس_ورك_شيت_قيم": "gsheets.models.WorkSheet.values",
    "جشيتس_وث_2_جلب_كريدينتيالس": "gsheets.oauth2.get_credentials",
    "جشيتس_وث_2_سكوبيس": "gsheets.oauth2.Scopes",
    "جشيتس_وث_2_سكوبيس_جلب": "gsheets.oauth2.Scopes.get",
    "جشيتس_ورلس_شيت_ورل": "gsheets.urls.SheetUrl",
    "جشيتس_ورلس_شيت_ورل_إلى_نص": "gsheets.urls.SheetUrl.to_string",
    "جشيتس_ورلس_شيت_ورل_فروم_نص": "gsheets.urls.SheetUrl.from_string",
    "جشيتس_يكسبورت_اكتب_داتافرام": "gsheets.export.write_dataframe",
    "جشيتس_يكسبورت_اكتب_كسف": "gsheets.export.write_csv",
}

GSHEETS_CONSTS = {
    "جشيتس_باكيند_SHEET": "gsheets.backend.SHEET",
    "جشيتس_باكيند_فيليوردير": "gsheets.backend.FILEORDER",
    "جشيتس_وث_2_ستوراج": "gsheets.oauth2.STORAGE",
    "جشيتس_وث_2_سكوبيس_2": "gsheets.oauth2.SCOPES",
    "جشيتس_وث_2_سيكريتس": "gsheets.oauth2.SECRETS",
    "جشيتس_يكسبورت_MAKE_فيلينام": "gsheets.export.MAKE_FILENAME",
    "جشيتس_يكسبورت_دياليكت": "gsheets.export.DIALECT",
    "جشيتس_يكسبورت_ينكودينج": "gsheets.export.ENCODING",
}

IMPORT_MODULES = ['gsheets', 'gsheets.api', 'gsheets.backend', 'gsheets.coordinates', 'gsheets.export', 'gsheets.models', 'gsheets.oauth2', 'gsheets.tools', 'gsheets.urls']
IMPORT_CHECK = r"(?<![\w.])(?:gsheets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GSHEETS_HELP = [
    "# gsheets - مكتبة gsheets للغة APL",
]

_GSHEETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gsheets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GSHEETS_CONSTS:
        return GSHEETS_CONSTS[word]
    if word in GSHEETS_FUNCS:
        return GSHEETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GSHEETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GSHEETS_TOKEN.sub(_gsheets_replace, text)
