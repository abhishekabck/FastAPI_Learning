from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# sqlite3
"""
SQLALCHEMY_DATABASE_URL = "sqlite:///./todos_app.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False})
"""

# postgresql
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:5844@localhost/ToDoDatabase"

# mysql
# SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:your_password@localhost/ToDoDatabase"
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()