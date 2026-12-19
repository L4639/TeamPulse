
from database import User


def get_demo_user(db, role):
    """Find the demonstration user for the selected role."""

    return db.query(User).filter(
        User.role == role
    ).first()


def get_scoped_query(db, model, role):
    """Return only the records permitted for a role."""

    user = get_demo_user(db, role)

    query = db.query(model)

    # Admin can access all organisations
    if role == "Admin":
        return query

    if not user or not user.team_id:
        return query.filter(False)

    # Manager and Member can access only their own team
    return query.filter(
        model.organisation_id == user.organisation_id,
        model.team_id == user.team_id
    )
