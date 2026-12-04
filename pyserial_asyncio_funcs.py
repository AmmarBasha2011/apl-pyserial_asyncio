"""مولّد تلقائياً — مكتبة pyserial_asyncio لـ APL.

مكتبة serial_asyncio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية serial_asyncio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSERIAL_ASYNCIO_FUNCS = {
    "سيريال_اسينسيو_إنشاء_سيريال_كونيكتيون": "serial_asyncio.create_serial_connection",
    "سيريال_اسينسيو_افتح_سيريال_كونيكتيون": "serial_asyncio.open_serial_connection",
    "سيريال_اسينسيو_سيريال_ترانسبورت": "serial_asyncio.SerialTransport",
    "سيريال_اسينسيو_سيريال_ترانسبورت_أغلق": "serial_asyncio.SerialTransport.close",
    "سيريال_اسينسيو_سيريال_ترانسبورت_ابورت": "serial_asyncio.SerialTransport.abort",
    "سيريال_اسينسيو_سيريال_ترانسبورت_اكتب": "serial_asyncio.SerialTransport.write",
    "سيريال_اسينسيو_سيريال_ترانسبورت_اكتب_يوف": "serial_asyncio.SerialTransport.write_eof",
    "سيريال_اسينسيو_سيريال_ترانسبورت_باوس_ريدينج": "serial_asyncio.SerialTransport.pause_reading",
    "سيريال_اسينسيو_سيريال_ترانسبورت_جلب_اكتب_بوفير_حجم": "serial_asyncio.SerialTransport.get_write_buffer_size",
    "سيريال_اسينسيو_سيريال_ترانسبورت_جلب_يكسترا_معلومات": "serial_asyncio.SerialTransport.get_extra_info",
    "سيريال_اسينسيو_سيريال_ترانسبورت_ريسوم_ريدينج": "serial_asyncio.SerialTransport.resume_reading",
    "سيريال_اسينسيو_سيريال_ترانسبورت_ضبط_اكتب_بوفير_ليميتس": "serial_asyncio.SerialTransport.set_write_buffer_limits",
    "سيريال_اسينسيو_سيريال_ترانسبورت_فلوش": "serial_asyncio.SerialTransport.flush",
    "سيريال_اسينسيو_سيريال_ترانسبورت_كان_اكتب_يوف": "serial_asyncio.SerialTransport.can_write_eof",
    "سيريال_اسينسيو_سيريال_ترانسبورت_هل_كلوسينج": "serial_asyncio.SerialTransport.is_closing",
    "سيريال_اسينسيو_كونيكتيون_فور_سيريال": "serial_asyncio.connection_for_serial",
}

PYSERIAL_ASYNCIO_CONSTS = {
}

IMPORT_MODULES = ['serial_asyncio']
IMPORT_CHECK = r"(?<![\w.])(?:serial_asyncio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSERIAL_ASYNCIO_HELP = [
    "# pyserial_asyncio - مكتبة serial_asyncio للغة APL",
]

_PYSERIAL_ASYNCIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyserial_asyncio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSERIAL_ASYNCIO_CONSTS:
        return PYSERIAL_ASYNCIO_CONSTS[word]
    if word in PYSERIAL_ASYNCIO_FUNCS:
        return PYSERIAL_ASYNCIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSERIAL_ASYNCIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSERIAL_ASYNCIO_TOKEN.sub(_pyserial_asyncio_replace, text)
