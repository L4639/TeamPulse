
from database import User


def get_demo_user(db, role):
    """Find the demonstration user for the selected role."""

    return db.query(User).filter(
        User.role == role
    ).first()


def get_scoped_query(db, model, role):
    """Return only records permitted for a role or database user."""

    query = db.query(model)

    # Support both a User object and a role string.
    if isinstance(role, User):
        user = role
        role_name = user.role
    else:
        role_name = role
        user = get_demo_user(db, role_name)

    if role_name == "Admin":
        return query

    if role_name not in ("Manager", "Member"):
        return query.filter(False)

    if not user or not user.team_id:
        return query.filter(False)

    return query.filter(
        model.organisation_id == user.organisation_id,
        model.team_id == user.team_id
    )
