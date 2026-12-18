from sqlalchemy import *
from sqlalchemy.orm import Session


class DBSettings:
    @staticmethod
    def get_session():
        engine = create_engine(
            "postgresql+psycopg2://postgres:DIma567800@localhost:5432/pr8_db"
        )
        return Session(bind=engine)