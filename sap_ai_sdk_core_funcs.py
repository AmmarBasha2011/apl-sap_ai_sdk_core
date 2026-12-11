"""مولّد تلقائياً — مكتبة sap_ai_sdk_core لـ APL.

مكتبة ai_core_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_core_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAP_AI_SDK_CORE_FUNCS = {
    "ي_كور_سدك_استثناء_AI_كور_SDK_استثناء": "ai_core_sdk.exception.AICoreSDKException",
    "ي_كور_سدك_استثناء_AI_كور_ينفاليد_ينبوت_استثناء": "ai_core_sdk.exception.AICoreInvalidInputException",
    "ي_كور_سدك_تراكينج_تراكينج_تراكينج": "ai_core_sdk.tracking.tracking.Tracking",
    "ي_كور_سدك_تراكينج_تراكينج_تراكينج_احذف": "ai_core_sdk.tracking.tracking.Tracking.delete",
    "ي_كور_سدك_تراكينج_تراكينج_تراكينج_سجل_ميتريكس": "ai_core_sdk.tracking.tracking.Tracking.log_metrics",
    "ي_كور_سدك_تراكينج_تراكينج_تراكينج_ضبط_تاجس": "ai_core_sdk.tracking.tracking.Tracking.set_tags",
    "ي_كور_سدك_تراكينج_تراكينج_تراكينج_ضبط_كوستوم_معلومات": "ai_core_sdk.tracking.tracking.Tracking.set_custom_info",
    "ي_كور_سدك_تراكينج_تراكينج_تراكينج_كويري": "ai_core_sdk.tracking.tracking.Tracking.query",
    "ي_كور_سدك_تراكينج_تراكينج_تراكينج_موديفي": "ai_core_sdk.tracking.tracking.Tracking.modify",
    "ي_كور_سدك_ريساورك_كلينتس_ابليكاتيونس_كلينت_ابليكاتيونس_كلينت": "ai_core_sdk.resource_clients.applications_client.ApplicationsClient",
    "ي_كور_سدك_ريساورك_كلينتس_ابليكاتيونس_كلينت_ابليكاتيونس_كلينت_إنشاء": "ai_core_sdk.resource_clients.applications_client.ApplicationsClient.create",
    "ي_كور_سدك_ريساورك_كلينتس_ابليكاتيونس_كلينت_ابليكاتيونس_كلينت_احذف": "ai_core_sdk.resource_clients.applications_client.ApplicationsClient.delete",
    "ي_كور_سدك_ريساورك_كلينتس_ابليكاتيونس_كلينت_ابليكاتيونس_كلينت_جلب": "ai_core_sdk.resource_clients.applications_client.ApplicationsClient.get",
    "ي_كور_سدك_ريساورك_كلينتس_ابليكاتيونس_كلينت_ابليكاتيونس_كلينت_جلب_ستاتوس": "ai_core_sdk.resource_clients.applications_client.ApplicationsClient.get_status",
    "ي_كور_سدك_ريساورك_كلينتس_ابليكاتيونس_كلينت_ابليكاتيونس_كلينت_ريفريش": "ai_core_sdk.resource_clients.applications_client.ApplicationsClient.refresh",
    "ي_كور_سدك_ريساورك_كلينتس_ابليكاتيونس_كلينت_ابليكاتيونس_كلينت_كويري": "ai_core_sdk.resource_clients.applications_client.ApplicationsClient.query",
    "ي_كور_سدك_ريساورك_كلينتس_ابليكاتيونس_كلينت_ابليكاتيونس_كلينت_موديفي": "ai_core_sdk.resource_clients.applications_client.ApplicationsClient.modify",
    "ي_كور_سدك_ريساورك_كلينتس_دوكير_ريجيستري_سيكريتس_كلينت_دوكير_ريجيستري_سيكريتس_كلينت": "ai_core_sdk.resource_clients.docker_registry_secrets_client.DockerRegistrySecretsClient",
    "ي_كور_سدك_ريساورك_كلينتس_دوكير_ريجيستري_سيكريتس_كلينت_دوكير_ريجيستري_سيكريتس_كلينت_إنشاء": "ai_core_sdk.resource_clients.docker_registry_secrets_client.DockerRegistrySecretsClient.create",
    "ي_كور_سدك_ريساورك_كلينتس_دوكير_ريجيستري_سيكريتس_كلينت_دوكير_ريجيستري_سيكريتس_كلينت_احذف": "ai_core_sdk.resource_clients.docker_registry_secrets_client.DockerRegistrySecretsClient.delete",
    "ي_كور_سدك_ريساورك_كلينتس_دوكير_ريجيستري_سيكريتس_كلينت_دوكير_ريجيستري_سيكريتس_كلينت_جلب": "ai_core_sdk.resource_clients.docker_registry_secrets_client.DockerRegistrySecretsClient.get",
    "ي_كور_سدك_ريساورك_كلينتس_دوكير_ريجيستري_سيكريتس_كلينت_دوكير_ريجيستري_سيكريتس_كلينت_كويري": "ai_core_sdk.resource_clients.docker_registry_secrets_client.DockerRegistrySecretsClient.query",
    "ي_كور_سدك_ريساورك_كلينتس_دوكير_ريجيستري_سيكريتس_كلينت_دوكير_ريجيستري_سيكريتس_كلينت_موديفي": "ai_core_sdk.resource_clients.docker_registry_secrets_client.DockerRegistrySecretsClient.modify",
    "ي_كور_سدك_ريساورك_كلينتس_ريبوسيتوريس_كلينت_ريبوسيتوريس_كلينت": "ai_core_sdk.resource_clients.repositories_client.RepositoriesClient",
    "ي_كور_سدك_ريساورك_كلينتس_ريبوسيتوريس_كلينت_ريبوسيتوريس_كلينت_إنشاء": "ai_core_sdk.resource_clients.repositories_client.RepositoriesClient.create",
    "ي_كور_سدك_ريساورك_كلينتس_ريبوسيتوريس_كلينت_ريبوسيتوريس_كلينت_احذف": "ai_core_sdk.resource_clients.repositories_client.RepositoriesClient.delete",
    "ي_كور_سدك_ريساورك_كلينتس_ريبوسيتوريس_كلينت_ريبوسيتوريس_كلينت_جلب": "ai_core_sdk.resource_clients.repositories_client.RepositoriesClient.get",
    "ي_كور_سدك_ريساورك_كلينتس_ريبوسيتوريس_كلينت_ريبوسيتوريس_كلينت_كويري": "ai_core_sdk.resource_clients.repositories_client.RepositoriesClient.query",
    "ي_كور_سدك_ريساورك_كلينتس_ريبوسيتوريس_كلينت_ريبوسيتوريس_كلينت_موديفي": "ai_core_sdk.resource_clients.repositories_client.RepositoriesClient.modify",
    "ي_كور_سدك_ريساورك_كلينتس_سيكريتس_كلينت_سيكريتس_كلينت": "ai_core_sdk.resource_clients.secrets_client.SecretsClient",
    "ي_كور_سدك_ريساورك_كلينتس_سيكريتس_كلينت_سيكريتس_كلينت_إنشاء": "ai_core_sdk.resource_clients.secrets_client.SecretsClient.create",
    "ي_كور_سدك_ريساورك_كلينتس_سيكريتس_كلينت_سيكريتس_كلينت_احذف": "ai_core_sdk.resource_clients.secrets_client.SecretsClient.delete",
    "ي_كور_سدك_ريساورك_كلينتس_سيكريتس_كلينت_سيكريتس_كلينت_كويري": "ai_core_sdk.resource_clients.secrets_client.SecretsClient.query",
    "ي_كور_سدك_ريساورك_كلينتس_سيكريتس_كلينت_سيكريتس_كلينت_موديفي": "ai_core_sdk.resource_clients.secrets_client.SecretsClient.modify",
    "ي_كور_سدك_ريساورك_كلينتس_كبي_كلينت_كبي_كلينت": "ai_core_sdk.resource_clients.kpi_client.KpiClient",
    "ي_كور_سدك_ريساورك_كلينتس_كبي_كلينت_كبي_كلينت_كويري": "ai_core_sdk.resource_clients.kpi_client.KpiClient.query",
    "ي_كور_سدك_ريساورك_كلينتس_ميتريكس_كلينت_ميتريكس_كور_كلينت": "ai_core_sdk.resource_clients.metrics_client.MetricsCoreClient",
    "ي_كور_سدك_ريساورك_كلينتس_ميتريكس_كلينت_ميتريكس_كور_كلينت_سجل_ميتريكس": "ai_core_sdk.resource_clients.metrics_client.MetricsCoreClient.log_metrics",
    "ي_كور_سدك_ريساورك_كلينتس_ميتريكس_كلينت_ميتريكس_كور_كلينت_ضبط_تاجس": "ai_core_sdk.resource_clients.metrics_client.MetricsCoreClient.set_tags",
    "ي_كور_سدك_ريساورك_كلينتس_ميتريكس_كلينت_ميتريكس_كور_كلينت_ضبط_كوستوم_معلومات": "ai_core_sdk.resource_clients.metrics_client.MetricsCoreClient.set_custom_info",
    "ي_كور_سدك_ريساورك_كلينتس_ميتريكس_كلينت_ميتريكس_كور_كلينت_موديفي": "ai_core_sdk.resource_clients.metrics_client.MetricsCoreClient.modify",
    "ي_كور_سدك_ريساورك_كلينتس_وبجيكت_ستور_سيكريتس_كلينت_وبجيكت_ستور_سيكريتس_كلينت": "ai_core_sdk.resource_clients.object_store_secrets_client.ObjectStoreSecretsClient",
    "ي_كور_سدك_ريساورك_كلينتس_وبجيكت_ستور_سيكريتس_كلينت_وبجيكت_ستور_سيكريتس_كلينت_إنشاء": "ai_core_sdk.resource_clients.object_store_secrets_client.ObjectStoreSecretsClient.create",
    "ي_كور_سدك_ريساورك_كلينتس_وبجيكت_ستور_سيكريتس_كلينت_وبجيكت_ستور_سيكريتس_كلينت_احذف": "ai_core_sdk.resource_clients.object_store_secrets_client.ObjectStoreSecretsClient.delete",
    "ي_كور_سدك_ريساورك_كلينتس_وبجيكت_ستور_سيكريتس_كلينت_وبجيكت_ستور_سيكريتس_كلينت_جلب": "ai_core_sdk.resource_clients.object_store_secrets_client.ObjectStoreSecretsClient.get",
    "ي_كور_سدك_ريساورك_كلينتس_وبجيكت_ستور_سيكريتس_كلينت_وبجيكت_ستور_سيكريتس_كلينت_كويري": "ai_core_sdk.resource_clients.object_store_secrets_client.ObjectStoreSecretsClient.query",
    "ي_كور_سدك_ريساورك_كلينتس_وبجيكت_ستور_سيكريتس_كلينت_وبجيكت_ستور_سيكريتس_كلينت_موديفي": "ai_core_sdk.resource_clients.object_store_secrets_client.ObjectStoreSecretsClient.modify",
    "ي_كور_سدك_ريساورك_كلينتس_ينتيرنال_ريست_كلينت_ينتيرنال_ريست_كلينت": "ai_core_sdk.resource_clients.internal_rest_client.InternalRestClient",
    "ي_كور_سدك_كريدينتيالس_VCAP_ينفيرونمينت": "ai_core_sdk.credentials.VCAPEnvironment",
    "ي_كور_سدك_كريدينتيالس_VCAP_ينفيرونمينت_جلب_سيرفيك": "ai_core_sdk.credentials.VCAPEnvironment.get_service",
    "ي_كور_سدك_كريدينتيالس_VCAP_ينفيرونمينت_جلب_سيرفيك_حسب_اسم": "ai_core_sdk.credentials.VCAPEnvironment.get_service_by_name",
    "ي_كور_سدك_كريدينتيالس_VCAP_ينفيرونمينت_فروم_قاموس": "ai_core_sdk.credentials.VCAPEnvironment.from_dict",
    "ي_كور_سدك_كريدينتيالس_VCAP_ينفيرونمينت_فروم_ينف": "ai_core_sdk.credentials.VCAPEnvironment.from_env",
    "ي_كور_سدك_كريدينتيالس_جلب_نيستيد_قيمة": "ai_core_sdk.credentials.get_nested_value",
    "ي_كور_سدك_كريدينتيالس_ريسولف_ريساورك_جمّع": "ai_core_sdk.credentials.resolve_resource_group",
    "ي_كور_سدك_كريدينتيالس_ريسولف_كريدينتيالس": "ai_core_sdk.credentials.resolve_credentials",
    "ي_كور_سدك_كريدينتيالس_ساورك": "ai_core_sdk.credentials.Source",
    "ي_كور_سدك_كريدينتيالس_سيرفيك": "ai_core_sdk.credentials.Service",
    "ي_كور_سدك_كريدينتيالس_سيرفيك_جلب": "ai_core_sdk.credentials.Service.get",
    "ي_كور_سدك_كريدينتيالس_فاليدات_كريدينتيالس": "ai_core_sdk.credentials.validate_credentials",
    "ي_كور_سدك_كريدينتيالس_فيتش_كريدينتيالس": "ai_core_sdk.credentials.fetch_credentials",
    "ي_كور_سدك_كريدينتيالس_كريدينتيالس_قيمة": "ai_core_sdk.credentials.CredentialsValue",
    "ي_كور_سدك_كريدينتيالس_يكستراكت_كريدينتيالس": "ai_core_sdk.credentials.extract_credentials",
    "ي_كور_سدك_كريدينتيالس_ينيت_كونف": "ai_core_sdk.credentials.init_conf",
    "ي_كور_سدك_كلي_إنشاء_إعداد": "ai_core_sdk.cli.create_config",
    "ي_كور_سدك_كلي_إنشاء_إعداد_ملف": "ai_core_sdk.cli.create_config_file",
    "ي_كور_سدك_كلي_برومبت_فور_ينبوت": "ai_core_sdk.cli.prompt_for_input",
    "ي_كور_سدك_كلي_جلب_أساس_ورل": "ai_core_sdk.cli.get_base_url",
    "ي_كور_سدك_كلي_جلب_اوث_ورل": "ai_core_sdk.cli.get_auth_url",
    "ي_كور_سدك_كلي_جلب_بروفيل_إعداد_مسار": "ai_core_sdk.cli.get_profile_config_path",
    "ي_كور_سدك_كلي_جلب_نص_قيمة": "ai_core_sdk.cli.get_str_value",
    "ي_كور_سدك_كلي_حمّل_سيرفيك_مفتاح": "ai_core_sdk.cli.load_service_key",
    "ي_كور_سدك_كلي_كونفيرم_ريساورك_جمّع": "ai_core_sdk.cli.confirm_resource_group",
    "ي_كور_سدك_كلي_هل_فاليد_ورل": "ai_core_sdk.cli.is_valid_url",
    "ي_كور_سدك_موديلس_أساس_موديلس_باسيك_اسم_ريسبونس": "ai_core_sdk.models.base_models.BasicNameResponse",
    "ي_كور_سدك_موديلس_أساس_موديلس_باسيك_اسم_ريسبونس_فروم_قاموس": "ai_core_sdk.models.base_models.BasicNameResponse.from_dict",
    "ي_كور_سدك_موديلس_أساس_موديلس_ميساج": "ai_core_sdk.models.base_models.Message",
    "ي_كور_سدك_موديلس_أساس_موديلس_ميساج_فروم_قاموس": "ai_core_sdk.models.base_models.Message.from_dict",
    "ي_كور_سدك_موديلس_ابليكاتيون_ابليكاتيون": "ai_core_sdk.models.application.Application",
    "ي_كور_سدك_موديلس_ابليكاتيون_ابليكاتيون_فروم_قاموس": "ai_core_sdk.models.application.Application.from_dict",
    "ي_كور_سدك_موديلس_ابليكاتيون_ريساورك_تزامن_ستاتوس_ابليكاتيون_ريساورك_تزامن_ستاتوس": "ai_core_sdk.models.application_resource_sync_status.ApplicationResourceSyncStatus",
    "ي_كور_سدك_موديلس_ابليكاتيون_ريساورك_تزامن_ستاتوس_ابليكاتيون_ريساورك_تزامن_ستاتوس_فروم_قاموس": "ai_core_sdk.models.application_resource_sync_status.ApplicationResourceSyncStatus.from_dict",
    "ي_كور_سدك_موديلس_ابليكاتيون_ساورك_ابليكاتيون_ساورك": "ai_core_sdk.models.application_source.ApplicationSource",
    "ي_كور_سدك_موديلس_ابليكاتيون_ساورك_ابليكاتيون_ساورك_فروم_قاموس": "ai_core_sdk.models.application_source.ApplicationSource.from_dict",
    "ي_كور_سدك_موديلس_ابليكاتيون_ستاتوس_ابليكاتيون_ستاتوس": "ai_core_sdk.models.application_status.ApplicationStatus",
    "ي_كور_سدك_موديلس_ابليكاتيون_ستاتوس_ابليكاتيون_ستاتوس_فروم_قاموس": "ai_core_sdk.models.application_status.ApplicationStatus.from_dict",
    "ي_كور_سدك_موديلس_ابليكاتيون_كويري_ريسبونس_ابليكاتيون_كويري_ريسبونس": "ai_core_sdk.models.application_query_response.ApplicationQueryResponse",
    "ي_كور_سدك_موديلس_ابليكاتيون_كويري_ريسبونس_ابليكاتيون_كويري_ريسبونس_فروم_قاموس": "ai_core_sdk.models.application_query_response.ApplicationQueryResponse.from_dict",
    "ي_كور_سدك_موديلس_دوكير_ريجيستري_سيكريت_دوكير_ريجيستري_سيكريت": "ai_core_sdk.models.docker_registry_secret.DockerRegistrySecret",
    "ي_كور_سدك_موديلس_دوكير_ريجيستري_سيكريت_دوكير_ريجيستري_سيكريت_فروم_قاموس": "ai_core_sdk.models.docker_registry_secret.DockerRegistrySecret.from_dict",
    "ي_كور_سدك_موديلس_دوكير_ريجيستري_سيكريت_كويري_ريسبونس_دوكير_ريجيستري_سيكريت_كويري_ريسبونس": "ai_core_sdk.models.docker_registry_secret_query_response.DockerRegistrySecretQueryResponse",
    "ي_كور_سدك_موديلس_دوكير_ريجيستري_سيكريت_كويري_ريسبونس_دوكير_ريجيستري_سيكريت_كويري_ريسبونس_فروم_قاموس": "ai_core_sdk.models.docker_registry_secret_query_response.DockerRegistrySecretQueryResponse.from_dict",
    "ي_كور_سدك_موديلس_ريبوسيتوري_ريبوسيتوري": "ai_core_sdk.models.repository.Repository",
    "ي_كور_سدك_موديلس_ريبوسيتوري_ريبوسيتوري_فروم_قاموس": "ai_core_sdk.models.repository.Repository.from_dict",
    "ي_كور_سدك_موديلس_ريبوسيتوري_ستاتوس_ريبوسيتوري_ستاتوس": "ai_core_sdk.models.repository_status.RepositoryStatus",
    "ي_كور_سدك_موديلس_ريبوسيتوري_كويري_ريسبونس_ريبوسيتوري_كويري_ريسبونس": "ai_core_sdk.models.repository_query_response.RepositoryQueryResponse",
    "ي_كور_سدك_موديلس_ريبوسيتوري_كويري_ريسبونس_ريبوسيتوري_كويري_ريسبونس_فروم_قاموس": "ai_core_sdk.models.repository_query_response.RepositoryQueryResponse.from_dict",
    "ي_كور_سدك_موديلس_ريساورك_جمّع_ريساورك_جمّع": "ai_core_sdk.models.resource_group.ResourceGroup",
    "ي_كور_سدك_موديلس_ريساورك_جمّع_ريساورك_جمّع_فروم_قاموس": "ai_core_sdk.models.resource_group.ResourceGroup.from_dict",
    "ي_كور_سدك_موديلس_ريساورك_جمّع_ستاتوس_ريساورك_جمّع_ستاتوس": "ai_core_sdk.models.resource_group_status.ResourceGroupStatus",
    "ي_كور_سدك_موديلس_ريساورك_جمّع_كويري_ريسبونس_ريساورك_جمّع_كويري_ريسبونس": "ai_core_sdk.models.resource_group_query_response.ResourceGroupQueryResponse",
    "ي_كور_سدك_موديلس_ريساورك_جمّع_كويري_ريسبونس_ريساورك_جمّع_كويري_ريسبونس_فروم_قاموس": "ai_core_sdk.models.resource_group_query_response.ResourceGroupQueryResponse.from_dict",
    "ي_كور_سدك_موديلس_سيكريت_سيكريت": "ai_core_sdk.models.secret.Secret",
    "ي_كور_سدك_موديلس_سيكريت_سيكريت_فروم_قاموس": "ai_core_sdk.models.secret.Secret.from_dict",
    "ي_كور_سدك_موديلس_سيكريت_كويري_ريسبونس_سيكريت_كويري_ريسبونس": "ai_core_sdk.models.secret_query_response.SecretQueryResponse",
    "ي_كور_سدك_موديلس_سيكريت_كويري_ريسبونس_سيكريت_كويري_ريسبونس_فروم_قاموس": "ai_core_sdk.models.secret_query_response.SecretQueryResponse.from_dict",
    "ي_كور_سدك_موديلس_كبي_كبي": "ai_core_sdk.models.kpi.Kpi",
    "ي_كور_سدك_موديلس_كبي_كبي_فروم_قاموس": "ai_core_sdk.models.kpi.Kpi.from_dict",
    "ي_كور_سدك_موديلس_وبجيكت_ستور_سيكريت_كويري_ريسبونس_وبجيكت_ستور_سيكريت_كويري_ريسبونس": "ai_core_sdk.models.object_store_secret_query_response.ObjectStoreSecretQueryResponse",
    "ي_كور_سدك_موديلس_وبجيكت_ستور_سيكريت_كويري_ريسبونس_وبجيكت_ستور_سيكريت_كويري_ريسبونس_فروم_قاموس": "ai_core_sdk.models.object_store_secret_query_response.ObjectStoreSecretQueryResponse.from_dict",
    "ي_كور_سدك_موديلس_وبجيكت_ستور_سيكريت_وبجيكت_ستور_سيكريت": "ai_core_sdk.models.object_store_secret.ObjectStoreSecret",
    "ي_كور_سدك_موديلس_وبجيكت_ستور_سيكريت_وبجيكت_ستور_سيكريت_فروم_قاموس": "ai_core_sdk.models.object_store_secret.ObjectStoreSecret.from_dict",
    "ي_كور_سدك_هيلبيرس_تسجيل_جلب_لوجير": "ai_core_sdk.helpers.logging.get_logger",
    "ي_كور_سدك_هيلبيرس_تسجيل_ضبط_سجل_ليفيل": "ai_core_sdk.helpers.logging.set_log_level",
    "ي_كور_سدك_هيلبيرس_جلب_هوم": "ai_core_sdk.helpers.get_home",
    "ي_كور_سدك_هيلبيرس_فورم_توب_سكيب_بارامس": "ai_core_sdk.helpers.form_top_skip_params",
    "ي_كور_سدك_هيلبيرس_كونستانتس_تيمياوتس": "ai_core_sdk.helpers.constants.Timeouts",
    "ي_كور_سدك_هيلبيرس_هل_ويثين_يكور": "ai_core_sdk.helpers.is_within_aicore",
    "ي_كور_سدك_ي_كور_ف_2_كلينت_AI_كور_V_2_كلينت": "ai_core_sdk.ai_core_v2_client.AICoreV2Client",
    "ي_كور_سدك_ي_كور_ف_2_كلينت_AI_كور_V_2_كلينت_فروم_ينف": "ai_core_sdk.ai_core_v2_client.AICoreV2Client.from_env",
}

SAP_AI_SDK_CORE_CONSTS = {
    "ي_كور_سدك_كريدينتيالس_AI_CORE_بريفيكس": "ai_core_sdk.credentials.AI_CORE_PREFIX",
    "ي_كور_سدك_كريدينتيالس_AUTH_يندبوينت_سوفيكس": "ai_core_sdk.credentials.AUTH_ENDPOINT_SUFFIX",
    "ي_كور_سدك_كريدينتيالس_ENV_VAR_VCAP_سيرفيسيس": "ai_core_sdk.credentials.ENV_VAR_VCAP_SERVICES",
    "ي_كور_سدك_كريدينتيالس_ENV_VAR_يكور_إعداد_FILE": "ai_core_sdk.credentials.ENV_VAR_AICORE_CONFIG_FILE",
    "ي_كور_سدك_كريدينتيالس_ENV_VAR_يكور_بروفيل": "ai_core_sdk.credentials.ENV_VAR_AICORE_PROFILE",
    "ي_كور_سدك_كريدينتيالس_ENV_VAR_يكور_سيرفيك_KEY": "ai_core_sdk.credentials.ENV_VAR_AICORE_SERVICE_KEY",
    "ي_كور_سدك_كريدينتيالس_VCAP_يكور_سيرفيك_NAME": "ai_core_sdk.credentials.VCAP_AICORE_SERVICE_NAME",
    "ي_كور_سدك_كلي_AI_CORE_بريفيكس": "ai_core_sdk.cli.AI_CORE_PREFIX",
    "ي_كور_سدك_كلي_API_V2_سوفيكس": "ai_core_sdk.cli.API_V2_SUFFIX",
    "ي_كور_سدك_كلي_MAX_TRIES": "ai_core_sdk.cli.MAX_TRIES",
    "ي_كور_سدك_كلي_OAUTH_TOKEN_سوفيكس": "ai_core_sdk.cli.OAUTH_TOKEN_SUFFIX",
    "ي_كور_سدك_كلي_افتراضي_إعداد": "ai_core_sdk.cli.DEFAULT_CONFIG",
    "ي_كور_سدك_كلي_افتراضي_بروفيل": "ai_core_sdk.cli.DEFAULT_PROFILE",
    "ي_كور_سدك_كلي_افتراضي_ريساورك_GROUP": "ai_core_sdk.cli.DEFAULT_RESOURCE_GROUP",
    "ي_كور_سدك_هيلبيرس_ENV_VAR_يكور_HOME_PATH": "ai_core_sdk.helpers.ENV_VAR_AICORE_HOME_PATH",
    "ي_كور_سدك_هيلبيرس_افتراضي_HOME_PATH": "ai_core_sdk.helpers.DEFAULT_HOME_PATH",
    "ي_كور_سدك_هيلبيرس_تسجيل_BASE_لوجير_NAME": "ai_core_sdk.helpers.logging.BASE_LOGGER_NAME",
    "ي_كور_سدك_هيلبيرس_تسجيل_DEBUG_ENV_VAR_NAME": "ai_core_sdk.helpers.logging.DEBUG_ENV_VAR_NAME",
    "ي_كور_سدك_هيلبيرس_تسجيل_افتراضي_LOG_LEVEL": "ai_core_sdk.helpers.logging.DEFAULT_LOG_LEVEL",
    "ي_كور_سدك_هيلبيرس_كونستانتس_AI_CORE_بريفيكس": "ai_core_sdk.helpers.constants.AI_CORE_PREFIX",
    "ي_كور_سدك_هيلبيرس_كونستانتس_AUTH_يندبوينت_سوفيكس": "ai_core_sdk.helpers.constants.AUTH_ENDPOINT_SUFFIX",
    "ي_كور_سدك_هيلبيرس_كونستانتس_DEBUG_ENV_VAR_NAME": "ai_core_sdk.helpers.constants.DEBUG_ENV_VAR_NAME",
    "ي_كور_سدك_هيلبيرس_كونستانتس_ENV_VAR_VCAP_سيرفيسيس": "ai_core_sdk.helpers.constants.ENV_VAR_VCAP_SERVICES",
    "ي_كور_سدك_هيلبيرس_كونستانتس_ENV_VAR_يكور_HOME_PATH": "ai_core_sdk.helpers.constants.ENV_VAR_AICORE_HOME_PATH",
    "ي_كور_سدك_هيلبيرس_كونستانتس_ENV_VAR_يكور_إعداد_FILE": "ai_core_sdk.helpers.constants.ENV_VAR_AICORE_CONFIG_FILE",
    "ي_كور_سدك_هيلبيرس_كونستانتس_ENV_VAR_يكور_بروفيل": "ai_core_sdk.helpers.constants.ENV_VAR_AICORE_PROFILE",
    "ي_كور_سدك_هيلبيرس_كونستانتس_ENV_VAR_يكور_سيرفيك_KEY": "ai_core_sdk.helpers.constants.ENV_VAR_AICORE_SERVICE_KEY",
    "ي_كور_سدك_هيلبيرس_كونستانتس_VCAP_يكور_سيرفيك_NAME": "ai_core_sdk.helpers.constants.VCAP_AICORE_SERVICE_NAME",
    "ي_كور_سدك_هيلبيرس_كونستانتس_افتراضي_HOME_PATH": "ai_core_sdk.helpers.constants.DEFAULT_HOME_PATH",
}

IMPORT_MODULES = ['ai_core_sdk', 'ai_core_sdk.ai_core_v2_client', 'ai_core_sdk.cli', 'ai_core_sdk.credentials', 'ai_core_sdk.exception', 'ai_core_sdk.helpers', 'ai_core_sdk.helpers.constants', 'ai_core_sdk.helpers.logging', 'ai_core_sdk.models.application', 'ai_core_sdk.models.application_query_response', 'ai_core_sdk.models.application_resource_sync_status', 'ai_core_sdk.models.application_source', 'ai_core_sdk.models.application_status', 'ai_core_sdk.models.base_models', 'ai_core_sdk.models.docker_registry_secret', 'ai_core_sdk.models.docker_registry_secret_query_response', 'ai_core_sdk.models.kpi', 'ai_core_sdk.models.object_store_secret', 'ai_core_sdk.models.object_store_secret_query_response', 'ai_core_sdk.models.repository', 'ai_core_sdk.models.repository_query_response', 'ai_core_sdk.models.repository_status', 'ai_core_sdk.models.resource_group', 'ai_core_sdk.models.resource_group_query_response', 'ai_core_sdk.models.resource_group_status', 'ai_core_sdk.models.secret', 'ai_core_sdk.models.secret_query_response', 'ai_core_sdk.resource_clients.applications_client', 'ai_core_sdk.resource_clients.docker_registry_secrets_client', 'ai_core_sdk.resource_clients.internal_rest_client', 'ai_core_sdk.resource_clients.kpi_client', 'ai_core_sdk.resource_clients.metrics_client', 'ai_core_sdk.resource_clients.object_store_secrets_client', 'ai_core_sdk.resource_clients.repositories_client', 'ai_core_sdk.resource_clients.secrets_client', 'ai_core_sdk.tracking.tracking']
IMPORT_CHECK = r"(?<![\w.])(?:ai_core_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAP_AI_SDK_CORE_HELP = [
    "# sap_ai_sdk_core - مكتبة ai_core_sdk للغة APL",
]

_SAP_AI_SDK_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sap_ai_sdk_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAP_AI_SDK_CORE_CONSTS:
        return SAP_AI_SDK_CORE_CONSTS[word]
    if word in SAP_AI_SDK_CORE_FUNCS:
        return SAP_AI_SDK_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAP_AI_SDK_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAP_AI_SDK_CORE_TOKEN.sub(_sap_ai_sdk_core_replace, text)
