"""مولّد تلقائياً — مكتبة cerberus_python_client لـ APL.

مكتبة cerberus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cerberus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CERBERUS_PYTHON_CLIENT_FUNCS = {
    "سيربيروس_اوس_اوث_AWS_اوث": "cerberus.aws_auth.AWSAuth",
    "سيربيروس_اوس_اوث_AWS_اوث_جلب_توكين": "cerberus.aws_auth.AWSAuth.get_token",
    "سيربيروس_سيربيروس_كلينت_استثناء": "cerberus.CerberusClientException",
    "سيربيروس_كلينت_سيربيروس_كلينت": "cerberus.client.CerberusClient",
    "سيربيروس_كلينت_سيربيروس_كلينت_إنشاء_سدب": "cerberus.client.CerberusClient.create_sdb",
    "سيربيروس_كلينت_سيربيروس_كلينت_احذف_سدب": "cerberus.client.CerberusClient.delete_sdb",
    "سيربيروس_كلينت_سيربيروس_كلينت_احذف_سيكريت": "cerberus.client.CerberusClient.delete_secret",
    "سيربيروس_كلينت_سيربيروس_كلينت_احذف_ملف": "cerberus.client.CerberusClient.delete_file",
    "سيربيروس_كلينت_سيربيروس_كلينت_بوت_سيكريت": "cerberus.client.CerberusClient.put_secret",
    "سيربيروس_كلينت_سيربيروس_كلينت_بوت_ملف": "cerberus.client.CerberusClient.put_file",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_توكين": "cerberus.client.CerberusClient.get_token",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_رول": "cerberus.client.CerberusClient.get_role",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_روليس": "cerberus.client.CerberusClient.get_roles",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_حسب_اسم": "cerberus.client.CerberusClient.get_sdb_by_name",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_حسب_مسار": "cerberus.client.CerberusClient.get_sdb_by_path",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_حسب_يد": "cerberus.client.CerberusClient.get_sdb_by_id",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_سيكريت_فيرسيون_باثس": "cerberus.client.CerberusClient.get_sdb_secret_version_paths",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_سيكريت_فيرسيون_باثس_حسب_مسار": "cerberus.client.CerberusClient.get_sdb_secret_version_paths_by_path",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_مسار": "cerberus.client.CerberusClient.get_sdb_path",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_مفاتيح": "cerberus.client.CerberusClient.get_sdb_keys",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_يد": "cerberus.client.CerberusClient.get_sdb_id",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدب_يد_حسب_مسار": "cerberus.client.CerberusClient.get_sdb_id_by_path",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سدبس": "cerberus.client.CerberusClient.get_sdbs",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سيكريت": "cerberus.client.CerberusClient.get_secret",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سيكريت_فيرسيونس": "cerberus.client.CerberusClient.get_secret_versions",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سيكريتس": "cerberus.client.CerberusClient.get_secrets",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_سيكريتس_بيانات": "cerberus.client.CerberusClient.get_secrets_data",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_كاتيجوريس": "cerberus.client.CerberusClient.get_categories",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_ملف": "cerberus.client.CerberusClient.get_file",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_ملف_بيانات": "cerberus.client.CerberusClient.get_file_data",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_ملف_فيرسيونس": "cerberus.client.CerberusClient.get_file_versions",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_ملف_ميتاداتا": "cerberus.client.CerberusClient.get_file_metadata",
    "سيربيروس_كلينت_سيربيروس_كلينت_جلب_ميتاداتا": "cerberus.client.CerberusClient.get_metadata",
    "سيربيروس_كلينت_سيربيروس_كلينت_حدّث_سدب": "cerberus.client.CerberusClient.update_sdb",
    "سيربيروس_كلينت_سيربيروس_كلينت_سيكريت_ميرج": "cerberus.client.CerberusClient.secret_merge",
    "سيربيروس_كلينت_سيربيروس_كلينت_قائمة_روليس": "cerberus.client.CerberusClient.list_roles",
    "سيربيروس_كلينت_سيربيروس_كلينت_قائمة_سدبس": "cerberus.client.CerberusClient.list_sdbs",
    "سيربيروس_كلينت_سيربيروس_كلينت_قائمة_سيكريتس": "cerberus.client.CerberusClient.list_secrets",
    "سيربيروس_كلينت_سيربيروس_كلينت_قائمة_فيليس": "cerberus.client.CerberusClient.list_files",
    "سيربيروس_نيتورك_وتيل_احذف_ويث_إعادة_محاولة": "cerberus.network_util.delete_with_retry",
    "سيربيروس_نيتورك_وتيل_بوت_ويث_إعادة_محاولة": "cerberus.network_util.put_with_retry",
    "سيربيروس_نيتورك_وتيل_بوست_ويث_إعادة_محاولة": "cerberus.network_util.post_with_retry",
    "سيربيروس_نيتورك_وتيل_ثرو_يف_باد_ريسبونس": "cerberus.network_util.throw_if_bad_response",
    "سيربيروس_نيتورك_وتيل_جلب_ويث_إعادة_محاولة": "cerberus.network_util.get_with_retry",
    "سيربيروس_نيتورك_وتيل_رأس_ويث_إعادة_محاولة": "cerberus.network_util.head_with_retry",
    "سيربيروس_نيتورك_وتيل_ريكويست_ويث_إعادة_محاولة": "cerberus.network_util.request_with_retry",
    "سيربيروس_ورل_وتيل_ينسور_سينجل_تريلينج_سلاش": "cerberus.url_util.ensure_single_trailing_slash",
    "سيربيروس_ورل_وتيل_ينسور_نو_تريلينج_سلاش": "cerberus.url_util.ensure_no_trailing_slash",
    "سيربيروس_وسير_اوث_وسير_اوث": "cerberus.user_auth.UserAuth",
    "سيربيروس_وسير_اوث_وسير_اوث_تريجير_تشالينج": "cerberus.user_auth.UserAuth.trigger_challenge",
    "سيربيروس_وسير_اوث_وسير_اوث_تشيك_ريسبونس": "cerberus.user_auth.UserAuth.check_response",
    "سيربيروس_وسير_اوث_وسير_اوث_تشيك_مفا_كود": "cerberus.user_auth.UserAuth.check_mfa_code",
    "سيربيروس_وسير_اوث_وسير_اوث_جلب_اوث": "cerberus.user_auth.UserAuth.get_auth",
    "سيربيروس_وسير_اوث_وسير_اوث_جلب_توكين": "cerberus.user_auth.UserAuth.get_token",
    "سيربيروس_وسير_اوث_وسير_اوث_جلب_فاليد_ديفيك_سيليكتيون": "cerberus.user_auth.UserAuth.get_valid_device_selection",
    "سيربيروس_وسير_اوث_وسير_اوث_جلب_مفا": "cerberus.user_auth.UserAuth.get_mfa",
    "سيربيروس_وسير_اوث_وسير_اوث_مفا_تشيك": "cerberus.user_auth.UserAuth.mfa_check",
}

CERBERUS_PYTHON_CLIENT_CONSTS = {
    "سيربيروس_اوس_اوث_كلينت_فيرسيون": "cerberus.aws_auth.CLIENT_VERSION",
    "سيربيروس_كلينت_فيرسيون": "cerberus.CLIENT_VERSION",
    "سيربيروس_كلينت_كلينت_فيرسيون": "cerberus.client.CLIENT_VERSION",
    "سيربيروس_نيتورك_وتيل_افتراضي_RETRY_محاولة_رقم": "cerberus.network_util.DEFAULT_RETRY_ATTEMPT_NUMBER",
    "سيربيروس_وسير_اوث_كلينت_فيرسيون": "cerberus.user_auth.CLIENT_VERSION",
}

IMPORT_MODULES = ['cerberus', 'cerberus.aws_auth', 'cerberus.client', 'cerberus.network_util', 'cerberus.url_util', 'cerberus.user_auth']
IMPORT_CHECK = r"(?<![\w.])(?:cerberus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CERBERUS_PYTHON_CLIENT_HELP = [
    "# cerberus_python_client - مكتبة cerberus للغة APL",
]

_CERBERUS_PYTHON_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cerberus_python_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CERBERUS_PYTHON_CLIENT_CONSTS:
        return CERBERUS_PYTHON_CLIENT_CONSTS[word]
    if word in CERBERUS_PYTHON_CLIENT_FUNCS:
        return CERBERUS_PYTHON_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CERBERUS_PYTHON_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CERBERUS_PYTHON_CLIENT_TOKEN.sub(_cerberus_python_client_replace, text)
