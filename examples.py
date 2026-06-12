response = {
    200: {
        "description": "Successful analysis",
        "content": {
            "application/json": {
                "example": {
                    "Feedback": "This is amazing!",
                    "Sentiment": "POSITIVE",
                    "Score": 0.9994838237762451,
                }
            }
        },
    },
    422: {
        "description": "Validation error",
        "content": {
            "application/json": {
                "example": {
                    "detail": [
                        {
                            "type": "string_type",
                            "loc": ["body", "content"],
                            "msg": "Input should be a valid string",
                            "input": 2,
                        }
                    ]
                }
            }
        },
    },
}
