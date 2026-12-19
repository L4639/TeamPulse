
from sqlalchemy import func

from database import (
    SessionLocal,
    Organisation,
    Team,
    User
)


def get_team_summary():

    db = SessionLocal()

    try:
        results = (
            db.query(
                Organisation.name.label("organisation"),
                Team.name.label("team"),
                func.count(User.id).label("total_users")
            )
            .join(
                Team,
                Team.organisation_id == Organisation.id
            )
            .outerjoin(
                User,
                User.team_id == Team.id
            )
            .group_by(
                Organisation.name,
                Team.name
            )
            .all()
        )

        return results

    finally:
        db.close()


if __name__ == "__main__":

    summaries = get_team_summary()

    print("\nTEAM USER SUMMARY")
    print("-------------------------")

    for organisation, team, total_users in summaries:

        print("Organisation:", organisation)
        print("Team:", team)
        print("Total users:", total_users)
        print("-------------------------")
