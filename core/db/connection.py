from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session
import streamlit as st


def get_db_url() -> str:
    return st.secrets["database"]["url"]


def get_engine():
    return create_engine(
        get_db_url(),
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
    )


def get_session() -> Session:
    engine = get_engine()
    SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
    return SessionLocal()


def test_connection() -> bool:
    try:
        engine = get_engine()
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        return False
