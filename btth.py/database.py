from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

url_database = "mysql+pymysql://root:quan115426@localhost:3306/fastapi"
engine = create_engine(url_database)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()