import json
import re
from app.services.product_data import search_product_info
from app.models.database import SessionLocal
from app.models.lead import Lead


def get_product_info(query: str) -> str:
    """Search the FlowSync product knowledge base to answer user questions about features, pricing, integrations, security, and more.

    Args:
        query (str): The search query describing what product information the user wants.
    """
    return search_product_info(query)


def capture_lead(name: str, email: str, requirement: str) -> str:
    """Save lead information once you have collected the user's name, email, and project requirement through conversation. Only call this when all three fields have been clearly provided by the user. The email MUST be a valid email address.

    Args:
        name (str): The user's full name.
        email (str): The user's email address (must be valid format with @ and domain).
        requirement (str): A brief summary of the user's project requirement or use case.
    """
    # Validate email format
    if not email or not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
        return json.dumps({"status": "error", "message": f"Invalid email address: '{email}'. Please ask the user for a valid email."})

    # Validate name
    if not name or len(name.strip()) < 2:
        return json.dumps({"status": "error", "message": "Name is missing or too short. Please ask the user for their name."})

    # Validate requirement
    if not requirement or len(requirement.strip()) < 3:
        return json.dumps({"status": "error", "message": "Requirement is missing. Please ask the user about their use case."})

    db = SessionLocal()
    try:
        lead = Lead(name=name.strip(), email=email.strip(), requirement=requirement.strip())
        db.add(lead)
        db.commit()
        db.refresh(lead)
        return json.dumps({"status": "success", "name": name, "email": email, "requirement": requirement})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})
    finally:
        db.close()
