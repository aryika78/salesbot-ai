FLOWSYNC_KNOWLEDGE = {
    "overview": (
        "FlowSync is an AI-powered project management SaaS that helps teams plan, "
        "track, and deliver projects 3x faster. It combines task management, real-time "
        "collaboration, and smart automation in one platform."
    ),
    "features": {
        "smart_boards": "Kanban boards with AI-powered task prioritization and auto-assignment based on team capacity.",
        "time_tracking": "Built-in time tracking with automatic timesheets and billing integration.",
        "ai_assistant": "AI assistant that drafts project plans, summarizes standups, and predicts bottlenecks.",
        "integrations": "Native integrations with Slack, GitHub, Figma, Google Workspace, and 50+ tools.",
        "reporting": "Real-time dashboards with burndown charts, velocity tracking, and custom KPI widgets.",
        "collaboration": "Real-time document editing, threaded comments, and video huddles built-in.",
    },
    "pricing": {
        "starter": "$9/user/month - up to 10 users, 5 projects, basic integrations.",
        "professional": "$19/user/month - unlimited users & projects, AI assistant, advanced reporting.",
        "enterprise": "$39/user/month - SSO, audit logs, dedicated support, custom integrations, SLA.",
    },
    "differentiators": (
        "Unlike Jira or Asana, FlowSync uses AI to automate repetitive PM tasks. "
        "Our AI predicts project delays 2 weeks in advance with 87% accuracy. "
        "Teams report 40% less time in status meetings after adopting FlowSync."
    ),
    "security": (
        "SOC 2 Type II certified, GDPR compliant, 99.9% uptime SLA, "
        "end-to-end encryption, role-based access control, and SSO support."
    ),
    "onboarding": (
        "Free 14-day trial, no credit card required. Dedicated onboarding specialist "
        "for Professional and Enterprise plans. Migration support from Jira, Asana, Monday.com."
    ),
}


def search_product_info(query: str) -> str:
    """Search the FlowSync knowledge base for relevant information."""
    query_lower = query.lower()
    results = []

    if any(w in query_lower for w in ["what", "about", "overview", "describe", "flowsync"]):
        results.append(FLOWSYNC_KNOWLEDGE["overview"])

    if any(w in query_lower for w in ["feature", "can", "do", "capability", "offer"]):
        results.append("Key features:\n" + "\n".join(
            f"- {name.replace('_', ' ').title()}: {desc}"
            for name, desc in FLOWSYNC_KNOWLEDGE["features"].items()
        ))

    if any(w in query_lower for w in ["price", "pricing", "cost", "plan", "tier", "how much"]):
        results.append("Pricing plans:\n" + "\n".join(
            f"- {name.title()}: {desc}"
            for name, desc in FLOWSYNC_KNOWLEDGE["pricing"].items()
        ))

    if any(w in query_lower for w in ["different", "better", "compare", "vs", "why", "unique"]):
        results.append(FLOWSYNC_KNOWLEDGE["differentiators"])

    if any(w in query_lower for w in ["security", "secure", "compliance", "soc", "gdpr"]):
        results.append(FLOWSYNC_KNOWLEDGE["security"])

    if any(w in query_lower for w in ["trial", "start", "onboard", "migrate", "setup"]):
        results.append(FLOWSYNC_KNOWLEDGE["onboarding"])

    if any(w in query_lower for w in ["ai", "smart", "automat", "predict"]):
        results.append(FLOWSYNC_KNOWLEDGE["features"]["ai_assistant"])
        results.append(FLOWSYNC_KNOWLEDGE["differentiators"])

    if any(w in query_lower for w in ["integrat", "slack", "github", "connect"]):
        results.append(FLOWSYNC_KNOWLEDGE["features"]["integrations"])

    if not results:
        results.append(FLOWSYNC_KNOWLEDGE["overview"])
        results.append("Pricing: " + FLOWSYNC_KNOWLEDGE["pricing"]["starter"])

    return "\n\n".join(dict.fromkeys(results))
