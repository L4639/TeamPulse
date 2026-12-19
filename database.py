
import os
from datetime import datetime

from dotenv import load_dotenv
from sqlalchemy import (
    create_engine, Column, Integer, String,
    ForeignKey, DateTime, Text
)
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

# Database connection
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./data/teampulse.db"
)

if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()


# 1. Organisation table
class Organisation(Base):
    __tablename__ = "organisations"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)


# 2. Team table
class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    organisation_id = Column(
        Integer,
        ForeignKey("organisations.id"),
        nullable=False
    )


# 3. User table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    role = Column(String(20), nullable=False)

    organisation_id = Column(
        Integer,
        ForeignKey("organisations.id"),
        nullable=False
    )

    team_id = Column(
        Integer,
        ForeignKey("teams.id"),
        nullable=True
    )


# 4. Raw data table
class RawData(Base):
    __tablename__ = "raw_data"

    id = Column(Integer, primary_key=True)
    provider = Column(String(50), nullable=False)
    record_type = Column(String(50))
    content = Column(Text, nullable=False)

    organisation_id = Column(
        Integer,
        ForeignKey("organisations.id"),
        nullable=False
    )

    team_id = Column(
        Integer,
        ForeignKey("teams.id"),
        nullable=True
    )

    collected_at = Column(DateTime, default=datetime.utcnow)


# 5. Processed data table
class ProcessedData(Base):
    __tablename__ = "processed_data"

    id = Column(Integer, primary_key=True)
    provider = Column(String(50), nullable=False)
    record_type = Column(String(50))
    title = Column(String(250))
    value = Column(String(250))

    organisation_id = Column(
        Integer,
        ForeignKey("organisations.id"),
        nullable=False
    )

    team_id = Column(
        Integer,
        ForeignKey("teams.id"),
        nullable=True
    )

    created_at = Column(DateTime, default=datetime.utcnow)


# Create database tables
def initialize_database():
    os.makedirs("data", exist_ok=True)
    Base.metadata.create_all(bind=engine)


# Insert demonstration data
def seed_database():
    db = SessionLocal()

    try:
        if db.query(Organisation).first():
            return

        org = Organisation(name="Progress Demo")
        db.add(org)
        db.flush()

        team1 = Team(
            name="AI Engineering",
            organisation_id=org.id
        )

        team2 = Team(
            name="Data Analytics",
            organisation_id=org.id
        )

        db.add_all([team1, team2])
        db.flush()

        users = [
            User(
                name="Demo Admin",
                email="admin@teampulse.demo",
                role="Admin",
                organisation_id=org.id
            ),
            User(
                name="Demo Manager",
                email="manager@teampulse.demo",
                role="Manager",
                organisation_id=org.id,
                team_id=team1.id
            ),
            User(
                name="Demo Member",
                email="member@teampulse.demo",
                role="Member",
                organisation_id=org.id,
                team_id=team1.id
            ),
        ]

        db.add_all(users)
        db.commit()

    finally:
        db.close()


if __name__ == "__main__":
    initialize_database()
    seed_database()
    print("TeamPulse database created successfully!")
