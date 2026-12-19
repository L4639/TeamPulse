
import pytest
import requests

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import (
    Base,
    Organisation,
    Team,
    RawData,
    ProcessedData
)

from services.data_collector import (
    get_github_data,
    save_provider_data
)


def test_github_api_returns_data(monkeypatch):

    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {
                "full_name": "microsoft/vscode",
                "stargazers_count": 100,
                "open_issues_count": 20
            }

    monkeypatch.setattr(
        requests,
        "get",
        lambda *args, **kwargs: FakeResponse()
    )

    data = get_github_data()

    assert data["full_name"] == "microsoft/vscode"
    assert data["stargazers_count"] == 100


def test_github_api_failure(monkeypatch):

    def failed_request(*args, **kwargs):
        raise requests.Timeout("API timeout")

    monkeypatch.setattr(
        requests,
        "get",
        failed_request
    )

    with pytest.raises(requests.Timeout):
        get_github_data()


def test_raw_and_processed_data_are_saved():

    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    TestingSession = sessionmaker(bind=engine)
    db = TestingSession()

    try:
        org = Organisation(name="Test Org")
        db.add(org)
        db.flush()

        team = Team(
            name="Test Team",
            organisation_id=org.id
        )
        db.add(team)
        db.flush()

        data = {
            "full_name": "microsoft/vscode",
            "stargazers_count": 100,
            "open_issues_count": 20
        }

        save_provider_data(
            db,
            "GitHub",
            data,
            org.id,
            team.id
        )

        db.commit()

        assert db.query(RawData).count() == 1
        assert db.query(ProcessedData).count() == 2

    finally:
        db.close()
        engine.dispose()

