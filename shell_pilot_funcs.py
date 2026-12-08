"""مولّد تلقائياً — مكتبة shell_pilot لـ APL.

مكتبة shell_pilot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shell_pilot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHELL_PILOT_FUNCS = {
    "شيل_بيلوت_اسينك_تدفق": "shell_pilot.AsyncStream",
    "شيل_بيلوت_اسينك_تدفق_أغلق": "shell_pilot.AsyncStream.close",
    "شيل_بيلوت_اسينك_تدفق_اقرأ_كل": "shell_pilot.AsyncStream.read_all",
    "شيل_بيلوت_اسينك_تدفق_تكرار_أسطر": "shell_pilot.AsyncStream.iter_lines",
    "شيل_بيلوت_اسينك_تدفق_تكرار_بايتات": "shell_pilot.AsyncStream.iter_bytes",
    "شيل_بيلوت_اسينك_تدفق_تيرمينات": "shell_pilot.AsyncStream.terminate",
    "شيل_بيلوت_اسينك_تدفق_كيل": "shell_pilot.AsyncStream.kill",
    "شيل_بيلوت_تدفق": "shell_pilot.Stream",
    "شيل_بيلوت_تدفق_أغلق": "shell_pilot.Stream.close",
    "شيل_بيلوت_تدفق_اقرأ_كل": "shell_pilot.Stream.read_all",
    "شيل_بيلوت_تدفق_تكرار_أسطر": "shell_pilot.Stream.iter_lines",
    "شيل_بيلوت_تدفق_تكرار_بايتات": "shell_pilot.Stream.iter_bytes",
    "شيل_بيلوت_تدفق_تيرمينات": "shell_pilot.Stream.terminate",
    "شيل_بيلوت_تدفق_كيل": "shell_pilot.Stream.kill",
    "شيل_بيلوت_شغّل": "shell_pilot.run",
    "شيل_بيلوت_شغّل_اسينك": "shell_pilot.run_async",
    "شيل_بيلوت_كمد": "shell_pilot.Cmd",
    "شيل_بيلوت_كمد_تدفق": "shell_pilot.Cmd.stream",
    "شيل_بيلوت_كمد_تدفق_اسينك": "shell_pilot.Cmd.stream_async",
    "شيل_بيلوت_كمد_شغّل": "shell_pilot.Cmd.run",
    "شيل_بيلوت_كمد_شغّل_اسينك": "shell_pilot.Cmd.run_async",
    "شيل_بيلوت_كمد_ويث_ستدين": "shell_pilot.Cmd.with_stdin",
    "شيل_بيلوت_كمد_ويث_كود": "shell_pilot.Cmd.with_cwd",
    "شيل_بيلوت_كمد_ويث_ينف": "shell_pilot.Cmd.with_env",
    "شيل_بيلوت_كوماند_خطأ": "shell_pilot.CommandError",
    "شيل_بيلوت_مهلة_منتهي": "shell_pilot.TimeoutExpired",
    "شيل_بيلوت_نتيجة": "shell_pilot.Result",
    "شيل_بيلوت_نتيجة_ريس_عند_خطأ": "shell_pilot.Result.raise_on_error",
}

SHELL_PILOT_CONSTS = {
}

IMPORT_MODULES = ['shell_pilot']
IMPORT_CHECK = r"(?<![\w.])(?:shell_pilot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHELL_PILOT_HELP = [
    "# shell_pilot - مكتبة shell_pilot للغة APL",
]

_SHELL_PILOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shell_pilot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHELL_PILOT_CONSTS:
        return SHELL_PILOT_CONSTS[word]
    if word in SHELL_PILOT_FUNCS:
        return SHELL_PILOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHELL_PILOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHELL_PILOT_TOKEN.sub(_shell_pilot_replace, text)
