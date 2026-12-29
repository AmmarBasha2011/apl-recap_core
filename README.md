Last updated: 2026-12-08

# مكتبة recap_core للغة APL

مكتبة recap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `recap`.

## التثبيت

```
عمار مكتبة تحميل recap_core
```

أو من داخل مشروعك:

```apl
استورد recap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `recap`، فلازم تكون متسطبة:

```
pip install recap-core
```

## الكلمات اللي بتضيفها

**126 عنصراً عربياً** (الدوال: 121، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريكاب_أنواع_إلى_قاموس` | `recap.types.to_dict` | دالة |
| `ريكاب_أنواع_اتحاد_نوع` | `recap.types.UnionType` | دالة |
| `ريكاب_أنواع_الياس_قاموس` | `recap.types.alias_dict` | دالة |
| `ريكاب_أنواع_بايتات_نوع` | `recap.types.BytesType` | دالة |
| `ريكاب_أنواع_بايتات_نوع_فاليدات` | `recap.types.BytesType.validate` | دالة |
| `ريكاب_أنواع_بروكسي_نوع` | `recap.types.ProxyType` | دالة |
| `ريكاب_أنواع_بروكسي_نوع_ريسولف` | `recap.types.ProxyType.resolve` | دالة |
| `ريكاب_أنواع_ريكاب_نوع` | `recap.types.RecapType` | دالة |
| `ريكاب_أنواع_ريكاب_نوع_ريجيستري` | `recap.types.RecapTypeRegistry` | دالة |
| `ريكاب_أنواع_ريكاب_نوع_ريجيستري_ريجيستير_الياس` | `recap.types.RecapTypeRegistry.register_alias` | دالة |
| `ريكاب_أنواع_ريكاب_نوع_ريجيستري_فروم_الياس` | `recap.types.RecapTypeRegistry.from_alias` | دالة |
| `ريكاب_أنواع_ريكاب_نوع_فاليدات` | `recap.types.RecapType.validate` | دالة |
| `ريكاب_أنواع_ريكاب_نوع_ماك_نولابل` | `recap.types.RecapType.make_nullable` | دالة |
| `ريكاب_أنواع_ريكاب_نوع_هل_نولابل` | `recap.types.RecapType.is_nullable` | دالة |
| `ريكاب_أنواع_ستروكت_نوع` | `recap.types.StructType` | دالة |
| `ريكاب_أنواع_ستروكت_نوع_فاليدات` | `recap.types.StructType.validate` | دالة |
| `ريكاب_أنواع_صحيح_نوع` | `recap.types.IntType` | دالة |
| `ريكاب_أنواع_صحيح_نوع_فاليدات` | `recap.types.IntType.validate` | دالة |
| `ريكاب_أنواع_طبّق_نوع` | `recap.types.MapType` | دالة |
| `ريكاب_أنواع_طبّق_نوع_فاليدات` | `recap.types.MapType.validate` | دالة |
| `ريكاب_أنواع_عشري_نوع` | `recap.types.FloatType` | دالة |
| `ريكاب_أنواع_عشري_نوع_فاليدات` | `recap.types.FloatType.validate` | دالة |
| `ريكاب_أنواع_فروم_قاموس` | `recap.types.from_dict` | دالة |
| `ريكاب_أنواع_قائمة_نوع` | `recap.types.ListType` | دالة |
| `ريكاب_أنواع_قائمة_نوع_فاليدات` | `recap.types.ListType.validate` | دالة |
| `ريكاب_أنواع_كلين_قاموس` | `recap.types.clean_dict` | دالة |
| `ريكاب_أنواع_منطقي_نوع` | `recap.types.BoolType` | دالة |
| `ريكاب_أنواع_نص_نوع` | `recap.types.StringType` | دالة |
| `ريكاب_أنواع_نص_نوع_فاليدات` | `recap.types.StringType.validate` | دالة |
| `ريكاب_أنواع_نول_نوع` | `recap.types.NullType` | دالة |
| `ريكاب_أنواع_ينوم_نوع` | `recap.types.EnumType` | دالة |
| `ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج` | `recap.storage.registry.RegistryStorage` | دالة |
| `ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_بوت` | `recap.storage.registry.RegistryStorage.put` | دالة |
| `ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_جلب` | `recap.storage.registry.RegistryStorage.get` | دالة |
| `ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_فيرسيونس` | `recap.storage.registry.RegistryStorage.versions` | دالة |
| `ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_لاتيست` | `recap.storage.registry.RegistryStorage.latest` | دالة |
| `ريكاب_ستوراج_ريجيستري_ريجيستري_ستوراج_لس` | `recap.storage.registry.RegistryStorage.ls` | دالة |
| `ريكاب_سيتينجس_ريكاب_سيتينجس` | `recap.settings.RecapSettings` | دالة |
| `ريكاب_سيتينجس_ريكاب_سيتينجس_ونساف_ورل` | `recap.settings.RecapSettings.unsafe_url` | دالة |
| `ريكاب_سيتينجس_مكديرس` | `recap.settings.mkdirs` | دالة |
| `ريكاب_سيرفير_جاتيوي_ستشيما` | `recap.server.gateway.schema` | دالة |
| `ريكاب_سيرفير_جاتيوي_لس` | `recap.server.gateway.ls` | دالة |
| `ريكاب_سيرفير_ريجيستري_بوت` | `recap.server.registry.put` | دالة |
| `ريكاب_سيرفير_ريجيستري_بوست` | `recap.server.registry.post` | دالة |
| `ريكاب_سيرفير_ريجيستري_جلب_ستوراج` | `recap.server.registry.get_storage` | دالة |
| `ريكاب_سيرفير_ريجيستري_فيرسيون` | `recap.server.registry.version` | دالة |
| `ريكاب_سيرفير_ريجيستري_فيرسيونس` | `recap.server.registry.versions` | دالة |
| `ريكاب_سيرفير_ريجيستري_لاتيست` | `recap.server.registry.latest` | دالة |
| `ريكاب_سيرفير_ريجيستري_لس` | `recap.server.registry.ls` | دالة |
| `ريكاب_كلي_ستشيما` | `recap.cli.schema` | دالة |
| `ريكاب_كلي_سيرف` | `recap.cli.serve` | دالة |
| `ريكاب_كلي_لس` | `recap.cli.ls` | دالة |
| `ريكاب_كلينتس_إنشاء_كلينت` | `recap.clients.create_client` | دالة |
| `ريكاب_كلينتس_بارس_ورل` | `recap.clients.parse_url` | دالة |
| `ريكاب_كلينتس_بوستجريسقل_بوستجريسقل_كلينت` | `recap.clients.postgresql.PostgresqlClient` | دالة |
| `ريكاب_كلينتس_بوستجريسقل_بوستجريسقل_كلينت_إنشاء` | `recap.clients.postgresql.PostgresqlClient.create` | دالة |
| `ريكاب_كلينتس_بوستجريسقل_بوستجريسقل_كلينت_ستشيما` | `recap.clients.postgresql.PostgresqlClient.schema` | دالة |
| `ريكاب_كلينتس_بوستجريسقل_بوستجريسقل_كلينت_لس_كاتالوجس` | `recap.clients.postgresql.PostgresqlClient.ls_catalogs` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كلينت` | `recap.clients.dbapi.DbapiClient` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كلينت_بارس` | `recap.clients.dbapi.DbapiClient.parse` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كلينت_ستشيما` | `recap.clients.dbapi.DbapiClient.schema` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كلينت_لس` | `recap.clients.dbapi.DbapiClient.ls` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كلينت_لس_تابليس` | `recap.clients.dbapi.DbapiClient.ls_tables` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كلينت_لس_ستشيماس` | `recap.clients.dbapi.DbapiClient.ls_schemas` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كلينت_لس_كاتالوجس` | `recap.clients.dbapi.DbapiClient.ls_catalogs` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كونفيرتير` | `recap.clients.dbapi.DbapiConverter` | دالة |
| `ريكاب_كلينتس_دبابي_دبابي_كونفيرتير_إلى_ريكاب` | `recap.clients.dbapi.DbapiConverter.to_recap` | دالة |
| `ريكاب_كلينتس_دبابي_كورسور` | `recap.clients.dbapi.Cursor` | دالة |
| `ريكاب_كلينتس_دبابي_كورسور_فيتشال` | `recap.clients.dbapi.Cursor.fetchall` | دالة |
| `ريكاب_كلينتس_دبابي_كورسور_فيتشماني` | `recap.clients.dbapi.Cursor.fetchmany` | دالة |
| `ريكاب_كلينتس_دبابي_كورسور_فيتشون` | `recap.clients.dbapi.Cursor.fetchone` | دالة |
| `ريكاب_كلينتس_دبابي_كورسور_يكسيكوت` | `recap.clients.dbapi.Cursor.execute` | دالة |
| `ريكاب_كلينتس_دبابي_كورسور_يكسيكوتيماني` | `recap.clients.dbapi.Cursor.executemany` | دالة |
| `ريكاب_كلينتس_دبابي_كونيكتيون` | `recap.clients.dbapi.Connection` | دالة |
| `ريكاب_كلينتس_دبابي_كونيكتيون_أغلق` | `recap.clients.dbapi.Connection.close` | دالة |
| `ريكاب_كلينتس_دبابي_كونيكتيون_رولباك` | `recap.clients.dbapi.Connection.rollback` | دالة |
| `ريكاب_كلينتس_دبابي_كونيكتيون_كورسور` | `recap.clients.dbapi.Connection.cursor` | دالة |
| `ريكاب_كلينتس_دبابي_كونيكتيون_كوميت` | `recap.clients.dbapi.Connection.commit` | دالة |
| `ريكاب_كلينتس_سقليت_SQ_ليت_كلينت` | `recap.clients.sqlite.SQLiteClient` | دالة |
| `ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_أضف_ينفورماتيون_ستشيما` | `recap.clients.sqlite.SQLiteClient.add_information_schema` | دالة |
| `ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_إنشاء` | `recap.clients.sqlite.SQLiteClient.create` | دالة |
| `ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_بارس` | `recap.clients.sqlite.SQLiteClient.parse` | دالة |
| `ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_ستشيما` | `recap.clients.sqlite.SQLiteClient.schema` | دالة |
| `ريكاب_كلينتس_سقليت_SQ_ليت_كلينت_لس` | `recap.clients.sqlite.SQLiteClient.ls` | دالة |
| `ريكاب_كلينتس_سنوفلاك_سنوفلاك_كلينت` | `recap.clients.snowflake.SnowflakeClient` | دالة |
| `ريكاب_كلينتس_سنوفلاك_سنوفلاك_كلينت_إنشاء` | `recap.clients.snowflake.SnowflakeClient.create` | دالة |
| `ريكاب_كلينتس_سنوفلاك_سنوفلاك_كلينت_لس_كاتالوجس` | `recap.clients.snowflake.SnowflakeClient.ls_catalogs` | دالة |
| `ريكاب_كلينتس_فس_فيليسيستيم_كلينت` | `recap.clients.fs.FilesystemClient` | دالة |
| `ريكاب_كلينتس_فس_فيليسيستيم_كلينت_إنشاء` | `recap.clients.fs.FilesystemClient.create` | دالة |
| `ريكاب_كلينتس_فس_فيليسيستيم_كلينت_بارس` | `recap.clients.fs.FilesystemClient.parse` | دالة |
| `ريكاب_كلينتس_فس_فيليسيستيم_كلينت_ستشيما` | `recap.clients.fs.FilesystemClient.schema` | دالة |
| `ريكاب_كلينتس_فس_فيليسيستيم_كلينت_لس` | `recap.clients.fs.FilesystemClient.ls` | دالة |
| `ريكاب_كلينتس_كلينت` | `recap.clients.Client` | دالة |
| `ريكاب_كلينتس_كلينت_إنشاء` | `recap.clients.Client.create` | دالة |
| `ريكاب_كلينتس_كلينت_بارس` | `recap.clients.Client.parse` | دالة |
| `ريكاب_كلينتس_كلينت_ستشيما` | `recap.clients.Client.schema` | دالة |
| `ريكاب_كلينتس_كلينت_لس` | `recap.clients.Client.ls` | دالة |
| `ريكاب_كلينتس_ميسقل_ميسقل_كلينت` | `recap.clients.mysql.MysqlClient` | دالة |
| `ريكاب_كلينتس_ميسقل_ميسقل_كلينت_إنشاء` | `recap.clients.mysql.MysqlClient.create` | دالة |
| `ريكاب_كلينتس_ميسقل_ميسقل_كلينت_بارس` | `recap.clients.mysql.MysqlClient.parse` | دالة |
| `ريكاب_كلينتس_ميسقل_ميسقل_كلينت_ستشيما` | `recap.clients.mysql.MysqlClient.schema` | دالة |
| `ريكاب_كلينتس_ميسقل_ميسقل_كلينت_لس` | `recap.clients.mysql.MysqlClient.ls` | دالة |
| `ريكاب_كوماندس_ستشيما` | `recap.commands.schema` | دالة |
| `ريكاب_كوماندس_ستشيما_فورمات` | `recap.commands.SchemaFormat` | دالة |
| `ريكاب_كوماندس_لس` | `recap.commands.ls` | دالة |
| `ريكاب_كونفيرتيرس_افرو_افرو_كونفيرتير` | `recap.converters.avro.AvroConverter` | دالة |
| `ريكاب_كونفيرتيرس_افرو_افرو_كونفيرتير_إلى_ريكاب` | `recap.converters.avro.AvroConverter.to_recap` | دالة |
| `ريكاب_كونفيرتيرس_افرو_افرو_كونفيرتير_فروم_ريكاب` | `recap.converters.avro.AvroConverter.from_recap` | دالة |
| `ريكاب_كونفيرتيرس_بوستجريسقل_بوستجريسقل_كونفيرتير` | `recap.converters.postgresql.PostgresqlConverter` | دالة |
| `ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير` | `recap.converters.json_schema.JSONSchemaConverter` | دالة |
| `ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير_إلى_ريكاب` | `recap.converters.json_schema.JSONSchemaConverter.to_recap` | دالة |
| `ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير_فروم_ريكاب` | `recap.converters.json_schema.JSONSchemaConverter.from_recap` | دالة |
| `ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير_هتبكس_ريتريف` | `recap.converters.json_schema.JSONSchemaConverter.httpx_retrieve` | دالة |
| `ريكاب_كونفيرتيرس_جسون_ستشيما_JSON_ستشيما_كونفيرتير_ورن_إلى_الياس` | `recap.converters.json_schema.JSONSchemaConverter.urn_to_alias` | دالة |
| `ريكاب_كونفيرتيرس_دبابي_دبابي_كونفيرتير` | `recap.converters.dbapi.DbapiConverter` | دالة |
| `ريكاب_كونفيرتيرس_دبابي_دبابي_كونفيرتير_إلى_ريكاب` | `recap.converters.dbapi.DbapiConverter.to_recap` | دالة |
| `ريكاب_كونفيرتيرس_سقليت_SQ_ليت_افينيتي` | `recap.converters.sqlite.SQLiteAffinity` | دالة |
| `ريكاب_كونفيرتيرس_سقليت_SQ_ليت_كونفيرتير` | `recap.converters.sqlite.SQLiteConverter` | دالة |
| `ريكاب_كونفيرتيرس_سقليت_SQ_ليت_كونفيرتير_جلب_افينيتي` | `recap.converters.sqlite.SQLiteConverter.get_affinity` | دالة |
| `ريكاب_كونفيرتيرس_سنوفلاك_سنوفلاك_كونفيرتير` | `recap.converters.snowflake.SnowflakeConverter` | دالة |
| `ريكاب_كونفيرتيرس_ميسقل_ميسقل_كونفيرتير` | `recap.converters.mysql.MysqlConverter` | دالة |
| `ريكاب_أنواع_ALIAS_REGEX` | `recap.types.ALIAS_REGEX` | ثابت |
| `ريكاب_كلينتس_ميسقل_MYSQL_كاتالوج_NAME` | `recap.clients.mysql.MYSQL_CATALOG_NAME` | ثابت |
| `ريكاب_كونفيرتيرس_بوستجريسقل_MAX_FIELD_SIZE` | `recap.converters.postgresql.MAX_FIELD_SIZE` | ثابت |
| `ريكاب_كونفيرتيرس_بوستجريسقل_افتراضي_ناميسباك` | `recap.converters.postgresql.DEFAULT_NAMESPACE` | ثابت |
| `ريكاب_كونفيرتيرس_سقليت_سقليت_MAX_طول` | `recap.converters.sqlite.SQLITE_MAX_LENGTH` | ثابت |
