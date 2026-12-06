# مكتبة gsheets للغة APL

مكتبة gsheets للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gsheets`.

## التثبيت

```
عمار مكتبة تحميل gsheets
```

أو من داخل مشروعك:

```apl
استورد gsheets
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gsheets`، فلازم تكون متسطبة:

```
pip install gsheets
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 70، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جشيتس_ابي_شيتس` | `gsheets.api.Sheets` | دالة |
| `جشيتس_ابي_شيتس_تيتليس` | `gsheets.api.Sheets.titles` | دالة |
| `جشيتس_ابي_شيتس_جد` | `gsheets.api.Sheets.find` | دالة |
| `جشيتس_ابي_شيتس_جلب` | `gsheets.api.Sheets.get` | دالة |
| `جشيتس_ابي_شيتس_فروم_ديفيلوبير_مفتاح` | `gsheets.api.Sheets.from_developer_key` | دالة |
| `جشيتس_ابي_شيتس_فروم_فيليس` | `gsheets.api.Sheets.from_files` | دالة |
| `جشيتس_ابي_شيتس_فيندال` | `gsheets.api.Sheets.findall` | دالة |
| `جشيتس_ابي_شيتس_يتيرفيليس` | `gsheets.api.Sheets.iterfiles` | دالة |
| `جشيتس_ابي_شيتس_يدس` | `gsheets.api.Sheets.ids` | دالة |
| `جشيتس_باكيند_بويلد_سيرفيك` | `gsheets.backend.build_service` | دالة |
| `جشيتس_باكيند_سبريدشيت` | `gsheets.backend.spreadsheet` | دالة |
| `جشيتس_باكيند_قيم` | `gsheets.backend.values` | دالة |
| `جشيتس_باكيند_كوت` | `gsheets.backend.quote` | دالة |
| `جشيتس_باكيند_يتيرفيليس` | `gsheets.backend.iterfiles` | دالة |
| `جشيتس_تولس_جمّع_قاموس` | `gsheets.tools.group_dict` | دالة |
| `جشيتس_تولس_دوكتيمبلات` | `gsheets.tools.doctemplate` | دالة |
| `جشيتس_تولس_قائمة_عرض` | `gsheets.tools.list_view` | دالة |
| `جشيتس_تولس_لازيبروبيرتي` | `gsheets.tools.lazyproperty` | دالة |
| `جشيتس_تولس_ونيكويد` | `gsheets.tools.uniqued` | دالة |
| `جشيتس_تولس_يفال_ساورك` | `gsheets.tools.eval_source` | دالة |
| `جشيتس_كورديناتيس_أساس_26` | `gsheets.coordinates.base26` | دالة |
| `جشيتس_كورديناتيس_أساس_26_صحيح` | `gsheets.coordinates.base26int` | دالة |
| `جشيتس_كورديناتيس_إيقاف_رو` | `gsheets.coordinates.StopRow` | دالة |
| `جشيتس_كورديناتيس_إيقاف_سيل` | `gsheets.coordinates.StopCell` | دالة |
| `جشيتس_كورديناتيس_إيقاف_كول` | `gsheets.coordinates.StopCol` | دالة |
| `جشيتس_كورديناتيس_بدء_رو` | `gsheets.coordinates.StartRow` | دالة |
| `جشيتس_كورديناتيس_بدء_رو_إيقاف_رو` | `gsheets.coordinates.StartRowStopRow` | دالة |
| `جشيتس_كورديناتيس_بدء_رو_إيقاف_سيل` | `gsheets.coordinates.StartRowStopCell` | دالة |
| `جشيتس_كورديناتيس_بدء_رو_إيقاف_كول` | `gsheets.coordinates.StartRowStopCol` | دالة |
| `جشيتس_كورديناتيس_بدء_سيل` | `gsheets.coordinates.StartCell` | دالة |
| `جشيتس_كورديناتيس_بدء_سيل_إيقاف_رو` | `gsheets.coordinates.StartCellStopRow` | دالة |
| `جشيتس_كورديناتيس_بدء_سيل_إيقاف_سيل` | `gsheets.coordinates.StartCellStopCell` | دالة |
| `جشيتس_كورديناتيس_بدء_سيل_إيقاف_كول` | `gsheets.coordinates.StartCellStopCol` | دالة |
| `جشيتس_كورديناتيس_بدء_كول` | `gsheets.coordinates.StartCol` | دالة |
| `جشيتس_كورديناتيس_بدء_كول_إيقاف_رو` | `gsheets.coordinates.StartColStopRow` | دالة |
| `جشيتس_كورديناتيس_بدء_كول_إيقاف_سيل` | `gsheets.coordinates.StartColStopCell` | دالة |
| `جشيتس_كورديناتيس_بدء_كول_إيقاف_كول` | `gsheets.coordinates.StartColStopCol` | دالة |
| `جشيتس_كورديناتيس_داوبل_شريحة` | `gsheets.coordinates.DoubleSlice` | دالة |
| `جشيتس_كورديناتيس_داوبل_شريحة_فروم_شريحة` | `gsheets.coordinates.DoubleSlice.from_slice` | دالة |
| `جشيتس_كورديناتيس_رو` | `gsheets.coordinates.Row` | دالة |
| `جشيتس_كورديناتيس_سيل` | `gsheets.coordinates.Cell` | دالة |
| `جشيتس_كورديناتيس_سيلس` | `gsheets.coordinates.Cells` | دالة |
| `جشيتس_كورديناتيس_شريحة` | `gsheets.coordinates.Slice` | دالة |
| `جشيتس_كورديناتيس_شريحة_فروم_شريحة` | `gsheets.coordinates.Slice.from_slice` | دالة |
| `جشيتس_كورديناتيس_كورديناتيس` | `gsheets.coordinates.Coordinates` | دالة |
| `جشيتس_كورديناتيس_كورديناتيس_فروم_نص` | `gsheets.coordinates.Coordinates.from_string` | دالة |
| `جشيتس_كورديناتيس_كول` | `gsheets.coordinates.Col` | دالة |
| `جشيتس_كورديناتيس_يمبتي` | `gsheets.coordinates.Empty` | دالة |
| `جشيتس_موديلس_سبريد_شيت` | `gsheets.models.SpreadSheet` | دالة |
| `جشيتس_موديلس_سبريد_شيت_إلى_كسف` | `gsheets.models.SpreadSheet.to_csv` | دالة |
| `جشيتس_موديلس_سبريد_شيت_جد` | `gsheets.models.SpreadSheet.find` | دالة |
| `جشيتس_موديلس_سبريد_شيت_جلب` | `gsheets.models.SpreadSheet.get` | دالة |
| `جشيتس_موديلس_سبريد_شيت_فيندال` | `gsheets.models.SpreadSheet.findall` | دالة |
| `جشيتس_موديلس_سبريد_شيت_قيم` | `gsheets.models.SpreadSheet.values` | دالة |
| `جشيتس_موديلس_شيتس_عرض` | `gsheets.models.SheetsView` | دالة |
| `جشيتس_موديلس_شيتس_عرض_تيتليس` | `gsheets.models.SheetsView.titles` | دالة |
| `جشيتس_موديلس_شيتس_عرض_يدس` | `gsheets.models.SheetsView.ids` | دالة |
| `جشيتس_موديلس_ورك_شيت` | `gsheets.models.WorkSheet` | دالة |
| `جشيتس_موديلس_ورك_شيت_إلى_فرام` | `gsheets.models.WorkSheet.to_frame` | دالة |
| `جشيتس_موديلس_ورك_شيت_إلى_كسف` | `gsheets.models.WorkSheet.to_csv` | دالة |
| `جشيتس_موديلس_ورك_شيت_عند` | `gsheets.models.WorkSheet.at` | دالة |
| `جشيتس_موديلس_ورك_شيت_قيم` | `gsheets.models.WorkSheet.values` | دالة |
| `جشيتس_وث_2_جلب_كريدينتيالس` | `gsheets.oauth2.get_credentials` | دالة |
| `جشيتس_وث_2_سكوبيس` | `gsheets.oauth2.Scopes` | دالة |
| `جشيتس_وث_2_سكوبيس_جلب` | `gsheets.oauth2.Scopes.get` | دالة |
| `جشيتس_ورلس_شيت_ورل` | `gsheets.urls.SheetUrl` | دالة |
| `جشيتس_ورلس_شيت_ورل_إلى_نص` | `gsheets.urls.SheetUrl.to_string` | دالة |
| `جشيتس_ورلس_شيت_ورل_فروم_نص` | `gsheets.urls.SheetUrl.from_string` | دالة |
| `جشيتس_يكسبورت_اكتب_داتافرام` | `gsheets.export.write_dataframe` | دالة |
| `جشيتس_يكسبورت_اكتب_كسف` | `gsheets.export.write_csv` | دالة |
| `جشيتس_باكيند_SHEET` | `gsheets.backend.SHEET` | ثابت |
| `جشيتس_باكيند_فيليوردير` | `gsheets.backend.FILEORDER` | ثابت |
| `جشيتس_وث_2_ستوراج` | `gsheets.oauth2.STORAGE` | ثابت |
| `جشيتس_وث_2_سكوبيس_2` | `gsheets.oauth2.SCOPES` | ثابت |
| `جشيتس_وث_2_سيكريتس` | `gsheets.oauth2.SECRETS` | ثابت |
| `جشيتس_يكسبورت_MAKE_فيلينام` | `gsheets.export.MAKE_FILENAME` | ثابت |
| `جشيتس_يكسبورت_دياليكت` | `gsheets.export.DIALECT` | ثابت |
| `جشيتس_يكسبورت_ينكودينج` | `gsheets.export.ENCODING` | ثابت |
