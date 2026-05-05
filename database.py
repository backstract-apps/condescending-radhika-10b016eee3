

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2ee60798805747a78e1d072e1070388f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5ODIwMzYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmN2ZjLWNmMDEtNzAyMC1iZDZiLTllOGJkY2Y0ZTIxMyJdfSwicnciOnsibnMiOlsiMDE5ZGY3ZmMtY2YwMS03MDIwLWJkNmItOWU4YmRjZjRlMjEzIl19fSwicmlkIjoiOTZjOGMyOGUtYjkxZC00NzI2LWIzMDctZTRiODdmNDZhN2Q2In0.pyQ0y1Kk6LqvxOF-MjMHvBw_c7jRZFhZipUr5jOag_ZPm2-VJdXUyiQ3CNe-VZnWtylN_nGXyTT6MwGLqW47Dw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

