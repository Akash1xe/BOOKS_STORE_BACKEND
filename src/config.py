from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str

    model_config = SettingsConfigDict(   # this will help us to read the .env file
        env_file=".env",
        extra="ignore"
    )



Config = Settings() # this will help us to access the settings anywhere in the project
