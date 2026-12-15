from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    slack_app_token: str = ""
    slack_bot_token: str = ""
    notion_token: str = ""
    notion_db_id: str = ""
    mcp_token_slack: str = ""
    mcp_token_cc: str = ""
    log_db_path: str = "logs.db"


settings = Settings()
