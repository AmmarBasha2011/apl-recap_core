"""مولّد تلقائياً — مكتبة recap_core لـ APL.

مكتبة recap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية recap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RECAP_CORE_FUNCS = {
    "ريكاب_أنواع_إلى_قاموس": "recap.types.to_dict",
    "ريكاب_أنواع_اتحاد_نوع": "recap.types.UnionType",
    "ريكاب_أنواع_الياس_قاموس": "recap.types.alias_dict",
    "ريكاب_أنواع_بايتات_نوع": "recap.types.BytesType",
    "ريكاب_أنواع_بايتات_نوع_فاليدات": "recap.types.BytesType.validate",
    "ريكاب_أنواع_بروكسي_نوع": "recap.types.ProxyType",
    "ريكاب_أنواع_بروكسي_نوع_ريسولف": "recap.types.ProxyType.resolve",
    "ريكاب_أنواع_ريكاب_نوع": "recap.types.RecapType",
    "ريكاب_أنواع_ريكاب_نوع_ريجيستري": "recap.types.RecapTypeRegistry",
    "ريكاب_أنواع_ريكاب_نوع_ريجيستري_ريجيستير_الياس": "recap.types.RecapTypeRegistry.register_alias",
    "ريكاب_أنواع_ريكاب_نوع_ريجيستري_فروم_الياس": "recap.types.RecapTypeRegistry.from_alias",
    "ريكاب_أنواع_ريكاب_نوع_فاليدات": "recap.types.RecapType.validate",
    "ريكاب_أنواع_ريكاب_نوع_ماك_نولابل": "recap.types.RecapType.make_nullable",
    "ريكاب_أنواع_ريكاب_نوع_هل_نولابل": "recap.types.RecapType.is_nullable",
    "ريكاب_أنواع_ستروكت_نوع": "recap.types.StructType",
    "ريكاب_أنواع_ستروكت_نوع_فاليدات": "recap.types.StructType.validate",
    "ريكاب_أنواع_صحيح_نوع": "recap.types.IntType",
    "ريكاب_أنواع_صحيح_نوع_فاليدات": "recap.types.IntType.validate",
    "ريكاب_أنواع_طبّق_نوع": "recap.types.MapType",
    "ريكاب_أنواع_طبّق_نوع_فاليدات": "recap.types.MapType.validate",
    "ريكاب_أنواع_عشري_نوع": "recap.types.FloatType",
    "ريكاب_أنواع_عشري_نوع_فاليدات": "recap.types.FloatType.validate",
    "ريكاب_أنواع_فروم_قاموس": "recap.types.from_dict",
    "ريكاب_أنواع_قائمة_نوع": "recap.types.ListType",
    "ريكاب_أنواع_قائمة_نوع_فاليدات": "recap.types.ListType.validate",
    "ريكاب_أنواع_كلين_قاموس": "recap.types.clean_dict",
    "ريكاب_أنواع_منطقي_نوع": "recap.types.BoolType",
    "ريكاب_أنواع_نص_نوع": "recap.types.StringType",
    "ريكاب_أنواع_نص_نوع_فاليدات": "recap.types.StringType.validate",
    "ريكاب_أنواع_نول_نوع": "recap.types.NullType",
    "ريكاب_أنواع_ينوم_نوع": "recap.types.EnumType",
    "ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج": "recap.storage.registry.RegistryStorage",
    "ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_بوت": "recap.storage.registry.RegistryStorage.put",
    "ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_جلب": "recap.storage.registry.RegistryStorage.get",
    "ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_فيرسيونس": "recap.storage.registry.RegistryStorage.versions",
    "ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_لاتيست": "recap.storage.registry.RegistryStorage.latest",
    "ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_لس": "recap.storage.registry.RegistryStorage.ls",
    "ريكاب_سيتينجس_ريكاب_سيتينجس": "recap.settings.RecapSettings",
    "ريكاب_سيتينجس_ريكاب_سيتينجس_ونساف_ورل": "recap.settings.RecapSettings.unsafe_url",
    "ريكاب_سيتينجس_مكديرس": "recap.settings.mkdirs",
    "ريكاب_سيرفير_جاتيوي_ستشيما": "recap.server.gateway.schema",
    "ريكاب_سيرفير_جاتيوي_لس": "recap.server.gateway.ls",
    "ريكاب_سيرفير_ريجيستري_بوت": "recap.server.registry.put",
    "ريكاب_سيرفير_ريجيستري_بوست": "recap.server.registry.post",
    "ريكاب_سيرفير_ريجيستري_جلب_ستوراج": "recap.server.registry.get_storage",
    "ريكاب_سيرفير_ريجيستري_فيرسيون": "recap.server.registry.version",
    "ريكاب_سيرفير_ريجيستري_فيرسيونس": "recap.server.registry.versions",
    "ريكاب_سيرفير_ريجيستري_لاتيست": "recap.server.registry.latest",
    "ريكاب_سيرفير_ريجيستري_لس": "recap.server.registry.ls",
    "ريكاب_كلي_ستشيما": "recap.cli.schema",
    "ريكاب_كلي_سيرف": "recap.cli.serve",
    "ريكاب_كلي_لس": "recap.cli.ls",
    "ريكاب_كلينتس_إنشاء_كلينت": "recap.clients.create_client",
    "ريكاب_كلينتس_بارس_ورل": "recap.clients.parse_url",
    "ريكاب_كلينتس_بوستجريسقل_بوستجريسقل_كلينت": "recap.clients.postgresql.PostgresqlClient",
    "ريكاب_كلينتس_بوستجريسقل_بوستجريسقل_كلينت_إنشاء": "recap.clients.postgresql.PostgresqlClient.create",
    "ريكاب_كلينتس_بوستجريسقل_بوستجريسقل_كلينت_ستشيما": "recap.clients.postgresql.PostgresqlClient.schema",
    "ريكاب_كلينتس_بوستجريسقل_بوستجريسقل_كلينت_لس_كاتالوجس": "recap.clients.postgresql.PostgresqlClient.ls_catalogs",
    "ريكاب_كلينتس_دبابي_دبابي_كلينت": "recap.clients.dbapi.DbapiClient",
    "ريكاب_كلينتس_دبابي_دبابي_كلينت_بارس": "recap.clients.dbapi.DbapiClient.parse",
    "ريكاب_كلينتس_دبابي_دبابي_كلينت_ستشيما": "recap.clients.dbapi.DbapiClient.schema",
    "ريكاب_كلينتس_دبابي_دبابي_كلينت_لس": "recap.clients.dbapi.DbapiClient.ls",
    "ريكاب_كلينتس_دبابي_دبابي_كلينت_لس_تابليس": "recap.clients.dbapi.DbapiClient.ls_tables",
    "ريكاب_كلينتس_دبابي_دبابي_كلينت_لس_ستشيماس": "recap.clients.dbapi.DbapiClient.ls_schemas",
    "ريكاب_كلينتس_دبابي_دبابي_كلينت_لس_كاتالوجس": "recap.clients.dbapi.DbapiClient.ls_catalogs",
    "ريكاب_كلينتس_دبابي_دبابي_كونفيرتير": "recap.clients.dbapi.DbapiConverter",
    "ريكاب_كلينتس_دبابي_دبابي_كونفيرتير_إلى_ريكاب": "recap.clients.dbapi.DbapiConverter.to_recap",
    "ريكاب_كلينتس_دبابي_كورسور": "recap.clients.dbapi.Cursor",
    "ريكاب_كلينتس_دبابي_كورسور_فيتشال": "recap.clients.dbapi.Cursor.fetchall",
    "ريكاب_كلينتس_دبابي_كورسور_فيتشماني": "recap.clients.dbapi.Cursor.fetchmany",
    "ريكاب_كلينتس_دبابي_كورسور_فيتشون": "recap.clients.dbapi.Cursor.fetchone",
    "ريكاب_كلينتس_دبابي_كورسور_يكسيكوت": "recap.clients.dbapi.Cursor.execute",
    "ريكاب_كلينتس_دبابي_كورسور_يكسيكوتيماني": "recap.clients.dbapi.Cursor.executemany",
    "ريكاب_كلينتس_دبابي_كونيكتيون": "recap.clients.dbapi.Connection",
    "ريكاب_كلينتس_دبابي_كونيكتيون_أغلق": "recap.clients.dbapi.Connection.close",
    "ريكاب_كلينتس_دبابي_كونيكتيون_رولباك": "recap.clients.dbapi.Connection.rollback",
    "ريكاب_كلينتس_دبابي_كونيكتيون_كورسور": "recap.clients.dbapi.Connection.cursor",
    "ريكاب_كلينتس_دبابي_كونيكتيون_كوميت": "recap.clients.dbapi.Connection.commit",
    "ريكاب_كلينتس_سقليت_SQ_ليت_كلينت": "recap.clients.sqlite.SQLiteClient",
    "ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_أضف_ينفورماتيون_ستشيما": "recap.clients.sqlite.SQLiteClient.add_information_schema",
    "ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_إنشاء": "recap.clients.sqlite.SQLiteClient.create",
    "ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_بارس": "recap.clients.sqlite.SQLiteClient.parse",
    "ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_ستشيما": "recap.clients.sqlite.SQLiteClient.schema",
    "ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_لس": "recap.clients.sqlite.SQLiteClient.ls",
    "ريكاب_كلينتس_سنوفلاك_سنوفلاك_كلينت": "recap.clients.snowflake.SnowflakeClient",
    "ريكاب_كلينتس_سنوفلاك_سنوفلاك_كلينت_إنشاء": "recap.clients.snowflake.SnowflakeClient.create",
    "ريكاب_كلينتس_سنوفلاك_سنوفلاك_كلينت_لس_كاتالوجس": "recap.clients.snowflake.SnowflakeClient.ls_catalogs",
    "ريكاب_كلينتس_فس_فيليسيستيم_كلينت": "recap.clients.fs.FilesystemClient",
    "ريكاب_كلينتس_فس_فيليسيستيم_كلينت_إنشاء": "recap.clients.fs.FilesystemClient.create",
    "ريكاب_كلينتس_فس_فيليسيستيم_كلينت_بارس": "recap.clients.fs.FilesystemClient.parse",
    "ريكاب_كلينتس_فس_فيليسيستيم_كلينت_ستشيما": "recap.clients.fs.FilesystemClient.schema",
    "ريكاب_كلينتس_فس_فيليسيستيم_كلينت_لس": "recap.clients.fs.FilesystemClient.ls",
    "ريكاب_كلينتس_كلينت": "recap.clients.Client",
    "ريكاب_كلينتس_كلينت_إنشاء": "recap.clients.Client.create",
    "ريكاب_كلينتس_كلينت_بارس": "recap.clients.Client.parse",
    "ريكاب_كلينتس_كلينت_ستشيما": "recap.clients.Client.schema",
    "ريكاب_كلينتس_كلينت_لس": "recap.clients.Client.ls",
    "ريكاب_كلينتس_ميسقل_ميسقل_كلينت": "recap.clients.mysql.MysqlClient",
    "ريكاب_كلينتس_ميسقل_ميسقل_كلينت_إنشاء": "recap.clients.mysql.MysqlClient.create",
    "ريكاب_كلينتس_ميسقل_ميسقل_كلينت_بارس": "recap.clients.mysql.MysqlClient.parse",
    "ريكاب_كلينتس_ميسقل_ميسقل_كلينت_ستشيما": "recap.clients.mysql.MysqlClient.schema",
    "ريكاب_كلينتس_ميسقل_ميسقل_كلينت_لس": "recap.clients.mysql.MysqlClient.ls",
    "ريكاب_كوماندس_ستشيما": "recap.commands.schema",
    "ريكاب_كوماندس_ستشيما_فورمات": "recap.commands.SchemaFormat",
    "ريكاب_كوماندس_لس": "recap.commands.ls",
    "ريكاب_كونفيرتيرس_افرو_افرو_كونفيرتير": "recap.converters.avro.AvroConverter",
    "ريكاب_كونفيرتيرس_افرو_افرو_كونفيرتير_إلى_ريكاب": "recap.converters.avro.AvroConverter.to_recap",
    "ريكاب_كونفيرتيرس_افرو_افرو_كونفيرتير_فروم_ريكاب": "recap.converters.avro.AvroConverter.from_recap",
    "ريكاب_كونفيرتيرس_بوستجريسقل_بوستجريسقل_كونفيرتير": "recap.converters.postgresql.PostgresqlConverter",
    "ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير": "recap.converters.json_schema.JSONSchemaConverter",
    "ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير_إلى_ريكاب": "recap.converters.json_schema.JSONSchemaConverter.to_recap",
    "ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير_فروم_ريكاب": "recap.converters.json_schema.JSONSchemaConverter.from_recap",
    "ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير_هتبكس_ريتريف": "recap.converters.json_schema.JSONSchemaConverter.httpx_retrieve",
    "ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير_ورن_إلى_الياس": "recap.converters.json_schema.JSONSchemaConverter.urn_to_alias",
    "ريكاب_كونفيرتيرس_دبابي_دبابي_كونفيرتير": "recap.converters.dbapi.DbapiConverter",
    "ريكاب_كونفيرتيرس_دبابي_دبابي_كونفيرتير_إلى_ريكاب": "recap.converters.dbapi.DbapiConverter.to_recap",
    "ريكاب_كونفيرتيرس_سقليت_SQ_ليت_افينيتي": "recap.converters.sqlite.SQLiteAffinity",
    "ريكاب_كونفيرتيرس_سقليت_SQ_ليت_كونفيرتير": "recap.converters.sqlite.SQLiteConverter",
    "ريكاب_كونفيرتيرس_سقليت_SQ_ليت_كونفيرتير_جلب_افينيتي": "recap.converters.sqlite.SQLiteConverter.get_affinity",
    "ريكاب_كونفيرتيرس_سنوفلاك_سنوفلاك_كونفيرتير": "recap.converters.snowflake.SnowflakeConverter",
    "ريكاب_كونفيرتيرس_ميسقل_ميسقل_كونفيرتير": "recap.converters.mysql.MysqlConverter",
}

RECAP_CORE_CONSTS = {
    "ريكاب_أنواع_ALIAS_REGEX": "recap.types.ALIAS_REGEX",
    "ريكاب_كلينتس_ميسقل_MYSQL_كاتالوج_NAME": "recap.clients.mysql.MYSQL_CATALOG_NAME",
    "ريكاب_كونفيرتيرس_بوستجريسقل_MAX_FIELD_SIZE": "recap.converters.postgresql.MAX_FIELD_SIZE",
    "ريكاب_كونفيرتيرس_بوستجريسقل_افتراضي_ناميسباك": "recap.converters.postgresql.DEFAULT_NAMESPACE",
    "ريكاب_كونفيرتيرس_سقليت_سقليت_MAX_طول": "recap.converters.sqlite.SQLITE_MAX_LENGTH",
}

IMPORT_MODULES = ['recap', 'recap.cli', 'recap.clients', 'recap.clients.dbapi', 'recap.clients.fs', 'recap.clients.mysql', 'recap.clients.postgresql', 'recap.clients.snowflake', 'recap.clients.sqlite', 'recap.commands', 'recap.converters.avro', 'recap.converters.dbapi', 'recap.converters.json_schema', 'recap.converters.mysql', 'recap.converters.postgresql', 'recap.converters.snowflake', 'recap.converters.sqlite', 'recap.server.gateway', 'recap.server.registry', 'recap.settings', 'recap.storage.registry', 'recap.types']
IMPORT_CHECK = r"(?<![\w.])(?:recap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RECAP_CORE_HELP = [
    "# recap_core - مكتبة recap للغة APL",
]

_RECAP_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _recap_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RECAP_CORE_CONSTS:
        return RECAP_CORE_CONSTS[word]
    if word in RECAP_CORE_FUNCS:
        return RECAP_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RECAP_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RECAP_CORE_TOKEN.sub(_recap_core_replace, text)
