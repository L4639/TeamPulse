
import base64
import json

from database import User


def get_authenticated_email(headers):
    """Read the authenticated user's identity from Azure App Service."""

    principal = None

    for key, value in headers.items():
        if key.lower() == "x-ms-client-principal":
            principal = value
            break

    if not principal:
        return None

    try:
        decoded = base64.b64decode(principal).decode("utf-8")
        identity = json.loads(decoded)

        claims = identity.get("claims", [])

        for claim in claims:
            claim_type = claim.get("typ", "").lower()

            if claim_type in (
                "preferred_username",
                "email",
                "emails",
                "upn"
            ):
                value = claim.get("val", "").strip().lower()
                if value:
                    return value

        return None

    except (ValueError, TypeError, json.JSONDecodeError):
        return None


def get_user_by_email(db, email):
    """Find the database user matching the authenticated email."""

    if not email:
        return None

    return db.query(User).filter(
        User.email == email.lower()
    ).first()


def get_scoped_query(db, model, user):
    """Return records permitted for the authenticated database user."""

    query = db.query(model)

    if not user:
        return query.filter(False)

    if user.role == "Admin":
        return query

    if user.role not in ("Manager", "Member"):
        return query.filter(False)

    if not user.team_id:
        return query.filter(False)

    return query.filter(
        model.organisation_id == user.organisation_id,
        model.team_id == user.team_id
    )
