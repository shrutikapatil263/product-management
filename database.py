from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url = "postgresql://postgres:ram@localhost:5432/my_first_database"
engine = create_engine(db_url)

Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()