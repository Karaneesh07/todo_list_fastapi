from sqlalchemy.orm import sessionmaker , declarative_base
from sqlalchemy import create_engine



db_url = "mysql+pymysql://root:Karan81888197@localhost/productdb"

engine = create_engine(db_url)
session = sessionmaker(autocommit = False , autoflush= False , bind = engine)

Base = declarative_base()

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()