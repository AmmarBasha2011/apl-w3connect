"""مولّد تلقائياً — مكتبة w3connect لـ APL.

مكتبة w3connect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية w3connect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

W3CONNECT_FUNCS = {
    "و_3_كونيكت_ادريس_هاندلير": "w3connect.AddressHandler",
    "و_3_كونيكت_ادريس_هاندلير_جلب": "w3connect.AddressHandler.get",
    "و_3_كونيكت_ادريس_هاندلير_خيارات": "w3connect.AddressHandler.options",
    "و_3_كونيكت_ادريس_هاندلير_ضبط_افتراضي_هيديرس": "w3connect.AddressHandler.set_default_headers",
    "و_3_كونيكت_ب_0_كس_جلب_اكاونت": "w3connect.b0x.get_account",
    "و_3_كونيكت_ب_0_كس_حمّل_مفتاح": "w3connect.b0x.load_key",
    "و_3_كونيكت_بالانك_هاندلير": "w3connect.BalanceHandler",
    "و_3_كونيكت_بالانك_هاندلير_جلب": "w3connect.BalanceHandler.get",
    "و_3_كونيكت_بالانك_هاندلير_خيارات": "w3connect.BalanceHandler.options",
    "و_3_كونيكت_بالانك_هاندلير_ضبط_افتراضي_هيديرس": "w3connect.BalanceHandler.set_default_headers",
    "و_3_كونيكت_بس_BBS_إنشاء_بوست_هاندلير": "w3connect.bbs.BBSCreatePostHandler",
    "و_3_كونيكت_بس_BBS_إنشاء_بوست_هاندلير_بوست": "w3connect.bbs.BBSCreatePostHandler.post",
    "و_3_كونيكت_بس_BBS_إنشاء_بوست_هاندلير_جلب": "w3connect.bbs.BBSCreatePostHandler.get",
    "و_3_كونيكت_بس_BBS_لوجين_هاندلير": "w3connect.bbs.BBSLoginHandler",
    "و_3_كونيكت_بس_BBS_لوجين_هاندلير_لوجين": "w3connect.bbs.BBSLoginHandler.login",
    "و_3_كونيكت_بس_BBS_يديت_بوست_هاندلير": "w3connect.bbs.BBSEditPostHandler",
    "و_3_كونيكت_بس_BBS_يديت_بوست_هاندلير_بوست": "w3connect.bbs.BBSEditPostHandler.post",
    "و_3_كونيكت_بس_BBS_يديت_بوست_هاندلير_جلب": "w3connect.bbs.BBSEditPostHandler.get",
    "و_3_كونيكت_بي_2_يميل_هاندلير": "w3connect.Pay2EmailHandler",
    "و_3_كونيكت_بي_2_يميل_هاندلير_جلب": "w3connect.Pay2EmailHandler.get",
    "و_3_كونيكت_ديكريبت_بيانات": "w3connect.decrypt_data",
    "و_3_كونيكت_ريكي": "w3connect.rekey",
    "و_3_كونيكت_ريوث": "w3connect.reauth",
    "و_3_كونيكت_سيند_هاندلير": "w3connect.SendHandler",
    "و_3_كونيكت_سيند_هاندلير_جلب": "w3connect.SendHandler.get",
    "و_3_كونيكت_شغّل_ب_0_كس": "w3connect.run_b0x",
    "و_3_كونيكت_مين": "w3connect.main",
    "و_3_كونيكت_ينكريبت_بيانات": "w3connect.encrypt_data",
}

W3CONNECT_CONSTS = {
    "و_3_كونيكت_BASE_CHAIN_ID": "w3connect.BASE_CHAIN_ID",
    "و_3_كونيكت_BASE_CHAIN_ID_تيستنيت": "w3connect.BASE_CHAIN_ID_TESTNET",
    "و_3_كونيكت_BASE_RPC": "w3connect.BASE_RPC",
    "و_3_كونيكت_BASE_RPC_تيستنيت": "w3connect.BASE_RPC_TESTNET",
    "و_3_كونيكت_BASE_USDC_كونتراكت": "w3connect.BASE_USDC_CONTRACT",
    "و_3_كونيكت_BASE_USDC_كونتراكت_تيستنيت": "w3connect.BASE_USDC_CONTRACT_TESTNET",
    "و_3_كونيكت_PUSDC_كونتراكت_BASE": "w3connect.PUSDC_CONTRACT_BASE",
    "و_3_كونيكت_بس_BASE_CHAIN_ID": "w3connect.bbs.BASE_CHAIN_ID",
    "و_3_كونيكت_بس_BASE_RPC_URL": "w3connect.bbs.BASE_RPC_URL",
    "و_3_كونيكت_بس_BASE_USDC_كونتراكت": "w3connect.bbs.BASE_USDC_CONTRACT",
    "و_3_كونيكت_بس_BBS_URL": "w3connect.bbs.BBS_URL",
    "و_3_كونيكت_بس_BBS_ستاكينج_كونتراكت": "w3connect.bbs.BBS_STAKING_CONTRACT",
}

IMPORT_MODULES = ['w3connect', 'w3connect.b0x', 'w3connect.bbs']
IMPORT_CHECK = r"(?<![\w.])(?:w3connect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

W3CONNECT_HELP = [
    "# w3connect - مكتبة w3connect للغة APL",
]

_W3CONNECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _w3connect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in W3CONNECT_CONSTS:
        return W3CONNECT_CONSTS[word]
    if word in W3CONNECT_FUNCS:
        return W3CONNECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def W3CONNECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _W3CONNECT_TOKEN.sub(_w3connect_replace, text)
