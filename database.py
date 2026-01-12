from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE = "sqlite:///recipes.db"

engine_database = create_engine(DATABASE, connect_args={"check_same_thread": False})
Session = sessionmaker(bind=engine_database)
Base_data = declarative_base()
