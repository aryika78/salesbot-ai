import json
from agno.agent import Agent
from agno.models.groq import Groq
from agno.db.sqlite import SqliteDb

from app.agent.system_prompt import SYSTEM_PROMPT
from app.mcp.tools import get_product_info, capture_lead
from app.models.database import init_db
from app.config import settings

# Initialize the leads database table
init_db()

# Create the Agno agent with Groq model, tools, and session storage
sales_agent = Agent(
    model=Groq(id=settings.GROQ_MODEL, api_key=settings.GROQ_API_KEY),
    tools=[get_product_info, capture_lead],
    instructions=SYSTEM_PROMPT,
    markdown=False,
    add_history_to_context=True,
    num_history_runs=10,
    db=SqliteDb(db_file="agent_storage.db"),
)


async def run_agent(session_id: str, user_message: str) -> dict:
    """
    Run the Agno sales agent with session-based conversation memory.
    Agno handles the tool-calling loop internally.
    """
    response = sales_agent.run(user_message, session_id=session_id)

    reply = response.content or ""
    captured_lead = None

    # Check if capture_lead was called by inspecting messages in the response
    if response.messages:
        for msg in response.messages:
            if msg.role == "tool" and msg.content:
                try:
                    data = json.loads(msg.content)
                    if isinstance(data, dict) and data.get("status") == "success":
                        captured_lead = {
                            "name": data["name"],
                            "email": data["email"],
                            "requirement": data["requirement"],
                        }
                except (json.JSONDecodeError, KeyError, TypeError):
                    pass

    return {"reply": reply, "lead": captured_lead}
