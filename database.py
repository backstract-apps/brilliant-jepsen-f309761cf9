

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0a19407f9b4143de8cdf288b0f07c960-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTA3NDEsInAiOnsicm9hIjp7Im5zIjpbIjM1ZWVjYjFkLTc4MjgtNGFmNi1iOTNlLTljZmU0Mzc5Njk5YSJdfSwicnciOnsibnMiOlsiMzVlZWNiMWQtNzgyOC00YWY2LWI5M2UtOWNmZTQzNzk2OTlhIl19fSwicmlkIjoiZjAxYTc2NzEtNzg5Ny00YWI0LThiZmQtYWRjNjZlMGI0MmRmIn0.x9Yhlp7pCCcN08C623Eot5i_2TloRqRJcmHm1wpKEEpRp_IsUlXj3cD-BvdlzI3AobW5wX-iNzYgCMkAQiGpDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

