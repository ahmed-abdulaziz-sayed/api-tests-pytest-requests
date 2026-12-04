"""JSON schemas used by the contract tests."""

POST = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
    },
}

COMMENT = {
    "type": "object",
    "required": ["postId", "id", "name", "email", "body"],
    "properties": {"postId": {"type": "integer"}, "id": {"type": "integer"}, "email": {"type": "string"}},
}

USER = {
    "type": "object",
    "required": ["id", "name", "username", "email", "address"],
    "properties": {"id": {"type": "integer"}, "address": {"type": "object"}},
}

BOOKING = {
    "type": "object",
    "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
    "properties": {
        "firstname": {"type": "string"},
        "lastname": {"type": "string"},
        "totalprice": {"type": "integer"},
        "depositpaid": {"type": "boolean"},
        "bookingdates": {
            "type": "object",
            "required": ["checkin", "checkout"],
        },
    },
}
