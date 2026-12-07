# مكتبة comment_parser للغة APL

مكتبة comment_parser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `comment_parser`.

## التثبيت

```
عمار مكتبة تحميل comment_parser
```

أو من داخل مشروعك:

```apl
استورد comment_parser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `comment_parser`، فلازم تكون متسطبة:

```
pip install comment_parser
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 20، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كومينت_بارسير_بارسيرس_بيثون_بارسير_يكستراكت_كومينتس` | `comment_parser.parsers.python_parser.extract_comments` | دالة |
| `كومينت_بارسير_بارسيرس_جس_بارسير_يكستراكت_كومينتس` | `comment_parser.parsers.js_parser.extract_comments` | دالة |
| `كومينت_بارسير_بارسيرس_جو_بارسير_يكستراكت_كومينتس` | `comment_parser.parsers.go_parser.extract_comments` | دالة |
| `كومينت_بارسير_بارسيرس_روبي_بارسير_يكستراكت_كومينتس` | `comment_parser.parsers.ruby_parser.extract_comments` | دالة |
| `كومينت_بارسير_بارسيرس_شيل_بارسير_يكستراكت_كومينتس` | `comment_parser.parsers.shell_parser.extract_comments` | دالة |
| `كومينت_بارسير_بارسيرس_ك_بارسير_يكستراكت_كومينتس` | `comment_parser.parsers.c_parser.extract_comments` | دالة |
| `كومينت_بارسير_بارسيرس_كومون_خطأ` | `comment_parser.parsers.common.Error` | دالة |
| `كومينت_بارسير_بارسيرس_كومون_كومينت` | `comment_parser.parsers.common.Comment` | دالة |
| `كومينت_بارسير_بارسيرس_كومون_كومينت_سطر_رقم` | `comment_parser.parsers.common.Comment.line_number` | دالة |
| `كومينت_بارسير_بارسيرس_كومون_كومينت_نص` | `comment_parser.parsers.common.Comment.text` | دالة |
| `كومينت_بارسير_بارسيرس_كومون_كومينت_هل_مولتيلين` | `comment_parser.parsers.common.Comment.is_multiline` | دالة |
| `كومينت_بارسير_بارسيرس_كومون_ملف_خطأ` | `comment_parser.parsers.common.FileError` | دالة |
| `كومينت_بارسير_بارسيرس_كومون_ونتيرميناتيد_كومينت_خطأ` | `comment_parser.parsers.common.UnterminatedCommentError` | دالة |
| `كومينت_بارسير_بارسيرس_هتمل_بارسير_يكستراكت_كومينتس` | `comment_parser.parsers.html_parser.extract_comments` | دالة |
| `كومينت_بارسير_كومينت_بارسير_بارس_خطأ` | `comment_parser.comment_parser.ParseError` | دالة |
| `كومينت_بارسير_كومينت_بارسير_خطأ` | `comment_parser.comment_parser.Error` | دالة |
| `كومينت_بارسير_كومينت_بارسير_مين` | `comment_parser.comment_parser.main` | دالة |
| `كومينت_بارسير_كومينت_بارسير_ونسوبورتيد_خطأ` | `comment_parser.comment_parser.UnsupportedError` | دالة |
| `كومينت_بارسير_كومينت_بارسير_يكستراكت_كومينتس` | `comment_parser.comment_parser.extract_comments` | دالة |
| `كومينت_بارسير_كومينت_بارسير_يكستراكت_كومينتس_فروم_نص` | `comment_parser.comment_parser.extract_comments_from_str` | دالة |
