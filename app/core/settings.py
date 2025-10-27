from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME:str="Drowsiness detection api"
    DATABASE_URL:str="sqlite:///./drowsiness.db"
    DEBUG:bool=True
    class Config:
        env_file=".env"

settings=Settings()
