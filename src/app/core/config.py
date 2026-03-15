from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Ecommerce Product Management"
    
    # Defaults set for Local SQL Server
    DB_SERVER: str = "localhost"
    DB_USER: str = "sa"
    DB_PASSWORD: str = "YourStrong!Passw0rd"
    DB_NAME: str = "ProductDB"
    # Port 1433 is standard for SQL Server
    DB_PORT: int = 1433
    
    OPENAI_API_KEY: str = "sk-placeholder"
# Added 'langgraph' option
    AI_PROVIDER: Literal["openai", "mock", "local", "langgraph"] = "langgraph"
    
    LOCAL_AI_BASE_URL: str = "http://localhost:11434" 
    LOCAL_AI_MODEL_NAME: str = "gemma3:1b"
# property decorators are used to define properties of the class.
    @property
    def SERVER_NAME(self) -> str:
        """SQL Server instance name"""
        return "(localdb)\\MSSQLLocalDB"
    
    @property
    def DATABASE_NAME(self) -> str:
        """Database name"""
        return "prodmgmt_fastapi_db"
    
    @property
    def ODBC_DRIVER(self) -> str:
        """ODBC driver name with URL-encoded spaces"""
        return "ODBC Driver 17 for SQL Server".replace(" ", "+")

    @property
    def DATABASE_URL(self) -> str:
        """Create the async connection URL for Windows Authentication using aioodbc"""
        return (
            f"mssql+aioodbc://{self.SERVER_NAME}/{self.DATABASE_NAME}?"
            f"driver={self.ODBC_DRIVER}&"
            f"Trusted_Connection=yes"
        )
    
    @property
    def DATABASE_URL_SYNC(self) -> str:
        """Create the sync connection URL for migrations"""
        return (
            f"mssql+pyodbc://{self.SERVER_NAME}/{self.DATABASE_NAME}?"
            f"driver={self.ODBC_DRIVER}&"
            f"Trusted_Connection=yes"
        )

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        """SQLAlchemy database URI"""
        return self.DATABASE_URL

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True, extra="ignore")

settings = Settings()