from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///fintrack.db")
Session = sessionmaker(bind=engine)
session = Session()
print("Database Connected")