import urllib.parse

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

user_name = "root"
password = "Shiv@7392"
host = "localhost"
port = "3306"
database_name = "sample"

db_url = f"mysql+pymysql://{user_name}:{urllib.parse.quote(password)}@{host}:{port}/{database_name}"
engine = create_engine(db_url)
session = sessionmaker(bind=engine, autocommit=False, autoflush=False)
