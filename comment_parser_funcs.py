"""مولّد تلقائياً — مكتبة comment_parser لـ APL.

مكتبة comment_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية comment_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMMENT_PARSER_FUNCS = {
    "كومينت_بارسير_بارسيرس_بيثون_بارسير_يكستراكت_كومينتس": "comment_parser.parsers.python_parser.extract_comments",
    "كومينت_بارسير_بارسيرس_جس_بارسير_يكستراكت_كومينتس": "comment_parser.parsers.js_parser.extract_comments",
    "كومينت_بارسير_بارسيرس_جو_بارسير_يكستراكت_كومينتس": "comment_parser.parsers.go_parser.extract_comments",
    "كومينت_بارسير_بارسيرس_روبي_بارسير_يكستراكت_كومينتس": "comment_parser.parsers.ruby_parser.extract_comments",
    "كومينت_بارسير_بارسيرس_شيل_بارسير_يكستراكت_كومينتس": "comment_parser.parsers.shell_parser.extract_comments",
    "كومينت_بارسير_بارسيرس_ك_بارسير_يكستراكت_كومينتس": "comment_parser.parsers.c_parser.extract_comments",
    "كومينت_بارسير_بارسيرس_كومون_خطأ": "comment_parser.parsers.common.Error",
    "كومينت_بارسير_بارسيرس_كومون_كومينت": "comment_parser.parsers.common.Comment",
    "كومينت_بارسير_بارسيرس_كومون_كومينت_سطر_رقم": "comment_parser.parsers.common.Comment.line_number",
    "كومينت_بارسير_بارسيرس_كومون_كومينت_نص": "comment_parser.parsers.common.Comment.text",
    "كومينت_بارسير_بارسيرس_كومون_كومينت_هل_مولتيلين": "comment_parser.parsers.common.Comment.is_multiline",
    "كومينت_بارسير_بارسيرس_كومون_ملف_خطأ": "comment_parser.parsers.common.FileError",
    "كومينت_بارسير_بارسيرس_كومون_ونتيرميناتيد_كومينت_خطأ": "comment_parser.parsers.common.UnterminatedCommentError",
    "كومينت_بارسير_بارسيرس_هتمل_بارسير_يكستراكت_كومينتس": "comment_parser.parsers.html_parser.extract_comments",
    "كومينت_بارسير_كومينت_بارسير_بارس_خطأ": "comment_parser.comment_parser.ParseError",
    "كومينت_بارسير_كومينت_بارسير_خطأ": "comment_parser.comment_parser.Error",
    "كومينت_بارسير_كومينت_بارسير_مين": "comment_parser.comment_parser.main",
    "كومينت_بارسير_كومينت_بارسير_ونسوبورتيد_خطأ": "comment_parser.comment_parser.UnsupportedError",
    "كومينت_بارسير_كومينت_بارسير_يكستراكت_كومينتس": "comment_parser.comment_parser.extract_comments",
    "كومينت_بارسير_كومينت_بارسير_يكستراكت_كومينتس_فروم_نص": "comment_parser.comment_parser.extract_comments_from_str",
}

COMMENT_PARSER_CONSTS = {
}

IMPORT_MODULES = ['comment_parser', 'comment_parser.comment_parser', 'comment_parser.parsers.c_parser', 'comment_parser.parsers.common', 'comment_parser.parsers.go_parser', 'comment_parser.parsers.html_parser', 'comment_parser.parsers.js_parser', 'comment_parser.parsers.python_parser', 'comment_parser.parsers.ruby_parser', 'comment_parser.parsers.shell_parser']
IMPORT_CHECK = r"(?<![\w.])(?:comment_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMMENT_PARSER_HELP = [
    "# comment_parser - مكتبة comment_parser للغة APL",
]

_COMMENT_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _comment_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMMENT_PARSER_CONSTS:
        return COMMENT_PARSER_CONSTS[word]
    if word in COMMENT_PARSER_FUNCS:
        return COMMENT_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMMENT_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMMENT_PARSER_TOKEN.sub(_comment_parser_replace, text)
