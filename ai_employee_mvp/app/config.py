from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Employee MVP"
    app_env: str = "development"
    app_debug: bool = True
    app_base_url: str = "http://localhost:8000"

    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"

    whatsapp_verify_token: str = ""
    whatsapp_phone_number_id: str = ""
    whatsapp_access_token: str = ""
    whatsapp_api_version: str = "v23.0"

    notification_mode: str = "console"
    notification_whatsapp_to: str = ""

    google_service_account_json_path: str = "service-account.json"
    google_sheet_id: str = ""
    default_timezone: str = "Asia/Baghdad"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)


settings = Settings()
