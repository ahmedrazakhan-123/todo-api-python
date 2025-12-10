from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    db_user: str
    db_password: str
    db_host: str
    db_name: str
    
    # This acts as the 'Instruction Manual' now
    model_config = SettingsConfigDict(env_file=".env")

    @property
    def database_url(self) -> str:
        return f"postgresql://{self.db_user}:{self.db_password}@{self.db_host}/{self.db_name}"

settings = Settings()

# Add this line at the bottom so you can see if it works when you run the file!
if __name__ == "__main__":
    print(settings.database_url)