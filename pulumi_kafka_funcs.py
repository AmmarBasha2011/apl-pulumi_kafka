"""مولّد تلقائياً — مكتبة pulumi_kafka لـ APL.

مكتبة pulumi_kafka للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pulumi_kafka، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PULUMI_KAFKA_FUNCS = {
    "بولومي_كافكا_اكل_اكل": "pulumi_kafka.acl.Acl",
    "بولومي_كافكا_اكل_اكل_ارجس": "pulumi_kafka.acl.AclArgs",
    "بولومي_كافكا_اكل_اكل_جلب": "pulumi_kafka.acl.Acl.get",
    "بولومي_كافكا_اوتبوتس_جلب_توبيكس_قائمة_نتيجة": "pulumi_kafka.outputs.GetTopicsListResult",
    "بولومي_كافكا_بروفيدير_بروفيدير": "pulumi_kafka.provider.Provider",
    "بولومي_كافكا_بروفيدير_بروفيدير_ارجس": "pulumi_kafka.provider.ProviderArgs",
    "بولومي_كافكا_بروفيدير_بروفيدير_تيرافورم_إعداد": "pulumi_kafka.provider.Provider.terraform_config",
    "بولومي_كافكا_توبيك_توبيك": "pulumi_kafka.topic.Topic",
    "بولومي_كافكا_توبيك_توبيك_ارجس": "pulumi_kafka.topic.TopicArgs",
    "بولومي_كافكا_توبيك_توبيك_جلب": "pulumi_kafka.topic.Topic.get",
    "بولومي_كافكا_كوتا_كوتا": "pulumi_kafka.quota.Quota",
    "بولومي_كافكا_كوتا_كوتا_ارجس": "pulumi_kafka.quota.QuotaArgs",
    "بولومي_كافكا_كوتا_كوتا_جلب": "pulumi_kafka.quota.Quota.get",
    "بولومي_كافكا_وسير_سكرام_كريدينتيال_وسير_سكرام_كريدينتيال": "pulumi_kafka.user_scram_credential.UserScramCredential",
    "بولومي_كافكا_وسير_سكرام_كريدينتيال_وسير_سكرام_كريدينتيال_ارجس": "pulumi_kafka.user_scram_credential.UserScramCredentialArgs",
    "بولومي_كافكا_وسير_سكرام_كريدينتيال_وسير_سكرام_كريدينتيال_جلب": "pulumi_kafka.user_scram_credential.UserScramCredential.get",
}

PULUMI_KAFKA_CONSTS = {
}

IMPORT_MODULES = ['pulumi_kafka', 'pulumi_kafka.acl', 'pulumi_kafka.get_topic', 'pulumi_kafka.get_topics', 'pulumi_kafka.outputs', 'pulumi_kafka.provider', 'pulumi_kafka.quota', 'pulumi_kafka.topic', 'pulumi_kafka.user_scram_credential']
IMPORT_CHECK = r"(?<![\w.])(?:pulumi_kafka)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PULUMI_KAFKA_HELP = [
    "# pulumi_kafka - مكتبة pulumi_kafka للغة APL",
]

_PULUMI_KAFKA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pulumi_kafka_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PULUMI_KAFKA_CONSTS:
        return PULUMI_KAFKA_CONSTS[word]
    if word in PULUMI_KAFKA_FUNCS:
        return PULUMI_KAFKA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PULUMI_KAFKA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PULUMI_KAFKA_TOKEN.sub(_pulumi_kafka_replace, text)
