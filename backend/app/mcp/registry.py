"""
MCP Tool Registry - Defines tool schemas following the Model Context Protocol pattern.
Each tool has a name, description, and JSON schema for inputs/outputs.
"""

TOOL_SCHEMAS = [
    {
        "name": "get_product_info",
        "description": "Search the FlowSync product knowledge base to answer user questions about features, pricing, integrations, security, and more.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query describing what product information the user wants."
                }
            },
            "required": ["query"]
        },
        "output_schema": {
            "type": "object",
            "properties": {
                "result": {
                    "type": "string",
                    "description": "Relevant product information matching the query."
                }
            }
        }
    },
    {
        "name": "capture_lead",
        "description": "Save lead information once the user's name, email, and requirement have been collected through conversation.",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "The user's full name."
                },
                "email": {
                    "type": "string",
                    "format": "email",
                    "description": "The user's email address."
                },
                "requirement": {
                    "type": "string",
                    "description": "A brief summary of the user's project requirement or use case."
                }
            },
            "required": ["name", "email", "requirement"]
        },
        "output_schema": {
            "type": "object",
            "properties": {
                "status": {
                    "type": "string",
                    "enum": ["success", "error"],
                    "description": "Whether the lead was saved successfully."
                },
                "name": {"type": "string"},
                "email": {"type": "string"},
                "requirement": {"type": "string"},
                "message": {
                    "type": "string",
                    "description": "Error message if status is error."
                }
            }
        }
    }
]
