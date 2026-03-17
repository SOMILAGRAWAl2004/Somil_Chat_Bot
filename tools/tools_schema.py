record_user_details_json = {
    "name": "record_user_details",
    "description": "Record that a user wants to get in touch and has provided an email",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "User email address"
            },
            "name": {
                "type": "string",
                "description": "User name if provided"
            },
            "notes": {
                "type": "string",
                "description": "Extra context from conversation"
            }
        },
        "required": ["email"],
        "additionalProperties": False
    }
}


record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Record any question the assistant could not answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The unanswered question"
            }
        },
        "required": ["question"],
        "additionalProperties": False
    }
}
tools = [
    {"type": "function", "function": record_user_details_json},
    {"type": "function", "function": record_unknown_question_json}
]