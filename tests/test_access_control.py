
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import (
    Base,
    Organisation,
    Team,
    User,
    ProcessedData
)

from services.access_control import get_scoped_query


@pytest.fixture
def db():
    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(engine)

    TestingSession = sessionmaker(bind=engine)
    session = TestingSession()

    org = Organisation(name="Test Organisation")
    session.add(org)
    session.flush()

    team1 = Team(
        name="AI Team",
        organisation_id=org.id
    )

    team2 = Team(
        name="Analytics Team",
        organisation_id=org.id
    )

    session.add_all([team1, team2])
    session.flush()

    users = [
        User(
            name="Admin",
            email="admin@test.com",
            role="Admin",
            organisation_id=org.id
        ),
        User(
            name="Manager",
            email="manager@test.com",
            role="Manager",
            organisation_id=org.id,
            team_id=team1.id
        ),
        User(
            name="Member",
            email="member@test.com",
            role="Member",
            organisation_id=org.id,
            team_id=team1.id
        ),
        User(
            name="Unknown",
            email="unknown@test.com",
            role="Unknown",
            organisation_id=org.id,
            team_id=team1.id
        )
    ]

    session.add_all(users)

    records = [
        ProcessedData(
            provider="GitHub",
            title="AI Project",
            value="Stars: 100",
            organisation_id=org.id,
            team_id=team1.id
        ),
        ProcessedData(
            provider="GitHub",
            title="Analytics Project",
            value="Stars: 50",
            organisation_id=org.id,
            team_id=team2.id
        )
    ]

    session.add_all(records)
    session.commit()

    yield session

    session.close()
    engine.dispose()


def get_test_user(db, email):
    return db.query(User).filter(
        User.email == email
    ).first()


def test_admin_can_see_all_records(db):
    user = get_test_user(db, "admin@test.com")

    query = get_scoped_query(db, ProcessedData, user)

    assert query.count() == 2


def test_manager_can_see_only_own_team(db):
    user = get_test_user(db, "manager@test.com")

    query = get_scoped_query(db, ProcessedData, user)

    assert query.count() == 1
    assert query.first().title == "AI Project"


def test_member_can_see_only_own_team(db):
    user = get_test_user(db, "member@test.com")

    query = get_scoped_query(db, ProcessedData, user)

    assert query.count() == 1
    assert query.first().title == "AI Project"


def test_invalid_role_sees_no_records(db):
    user = get_test_user(db, "unknown@test.com")

    query = get_scoped_query(db, ProcessedData, user)

    assert query.count() == 0
