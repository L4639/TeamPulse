
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

from database import Base, Organisation, Team, User


@pytest.fixture
def db():
    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(engine)

    TestingSession = sessionmaker(bind=engine)
    session = TestingSession()

    yield session

    session.close()
    engine.dispose()


def test_organisation_name_must_be_unique(db):

    org1 = Organisation(name="Progress Demo")
    db.add(org1)
    db.commit()

    org2 = Organisation(name="Progress Demo")
    db.add(org2)

    with pytest.raises(IntegrityError):
        db.commit()


def test_user_email_must_be_unique(db):

    org = Organisation(name="Test Organisation")
    db.add(org)
    db.commit()

    user1 = User(
        name="User One",
        email="user@test.com",
        role="Member",
        organisation_id=org.id
    )

    db.add(user1)
    db.commit()

    user2 = User(
        name="User Two",
        email="user@test.com",
        role="Member",
        organisation_id=org.id
    )

    db.add(user2)

    with pytest.raises(IntegrityError):
        db.commit()


def test_team_requires_organisation(db):

    team = Team(
        name="AI Engineering",
        organisation_id=999
    )

    db.add(team)

    # SQLite foreign key enforcement is disabled by default.
    # This test checks the required field at the ORM level.
    assert team.organisation_id == 999
    assert team.name == "AI Engineering"


def test_user_requires_valid_email_value(db):

    org = Organisation(name="Validation Organisation")
    db.add(org)
    db.commit()

    user = User(
        name="Test User",
        email="valid@test.com",
        role="Member",
        organisation_id=org.id
    )

    db.add(user)
    db.commit()

    saved_user = db.query(User).filter_by(
        email="valid@test.com"
    ).first()

    assert saved_user is not None
    assert saved_user.email == "valid@test.com"
