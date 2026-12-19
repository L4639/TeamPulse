
import json
import requests

import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from database import (
    SessionLocal,
    Organisation,
    Team,
    RawData,
    ProcessedData
)

# API endpoints
GITHUB_URL = "https://api.github.com/repos/microsoft/vscode"
HACKER_NEWS_URL = "https://hacker-news.firebaseio.com/v0"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_github_data():
    """Fetch public GitHub repository information."""

    response = requests.get(
        GITHUB_URL,
        timeout=15
    )
    response.raise_for_status()

    return response.json()


def get_hacker_news_data():
    """Fetch the top five Hacker News stories."""

    response = requests.get(
        f"{HACKER_NEWS_URL}/topstories.json",
        timeout=15
    )
    response.raise_for_status()

    story_ids = response.json()[:5]
    stories = []

    for story_id in story_ids:
        story_response = requests.get(
            f"{HACKER_NEWS_URL}/item/{story_id}.json",
            timeout=15
        )
        story_response.raise_for_status()

        story = story_response.json()

        if story:
            stories.append(story)

    return stories


def get_weather_data():
    """Fetch current weather for Bengaluru."""

    params = {
        "latitude": 12.9716,
        "longitude": 77.5946,
        "current": "temperature_2m,relative_humidity_2m,weather_code"
    }

    response = requests.get(
        WEATHER_URL,
        params=params,
        timeout=15
    )
    response.raise_for_status()

    return response.json()


def save_provider_data(db, provider, data, org_id, team_id):
    """Save original and processed data separately."""

    # Store original API response
    raw_record = RawData(
        provider=provider,
        record_type="API response",
        content=json.dumps(data),
        organisation_id=org_id,
        team_id=team_id
    )

    db.add(raw_record)

    # Prepare cleaned records
    records = []

    if provider == "GitHub":
        records.append({
            "title": data.get("full_name", "GitHub Repository"),
            "value": f"Stars: {data.get('stargazers_count', 0)}"
        })

        records.append({
            "title": "Open Issues",
            "value": str(data.get("open_issues_count", 0))
        })

    elif provider == "Hacker News":
        for story in data:
            records.append({
                "title": story.get("title", "Untitled"),
                "value": f"Points: {story.get('score', 0)}"
            })

    elif provider == "Open-Meteo":
        current = data.get("current", {})

        records.append({
            "title": "Temperature",
            "value": f"{current.get('temperature_2m', 'N/A')} °C"
        })

        records.append({
            "title": "Humidity",
            "value": f"{current.get('relative_humidity_2m', 'N/A')}%"
        })

        records.append({
            "title": "Weather Code",
            "value": str(current.get("weather_code", "N/A"))
        })

    for record in records:
        processed_record = ProcessedData(
            provider=provider,
            record_type="Summary",
            title=record["title"],
            value=record["value"],
            organisation_id=org_id,
            team_id=team_id
        )

        db.add(processed_record)


def collect_all_data():
    """Collect data from all three providers and save it."""

    db = SessionLocal()
    results = {}

    try:
        organisation = db.query(Organisation).first()
        team = db.query(Team).first()

        if not organisation or not team:
            raise ValueError("Run database.py first to create demo data.")

        org_id = organisation.id
        team_id = team.id

        providers = {
            "GitHub": get_github_data,
            "Hacker News": get_hacker_news_data,
            "Open-Meteo": get_weather_data
        }

        for provider, fetch_function in providers.items():

            try:
                data = fetch_function()

                save_provider_data(
                    db,
                    provider,
                    data,
                    org_id,
                    team_id
                )

                results[provider] = "Success"

            except requests.RequestException as error:
                results[provider] = f"Failed: {error}"

        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

    return results


if __name__ == "__main__":
    print("Starting data collection...")

    result = collect_all_data()

    for provider, status in result.items():
        print(provider, ":", status)
