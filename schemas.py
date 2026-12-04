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

TODO = {
    "type": "object",
    "required": ["userId", "id", "title", "completed"],
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "completed": {"type": "boolean"},
    },
}

ALBUM = {
    "type": "object",
    "required": ["userId", "id", "title"],
    "properties": {"userId": {"type": "integer"}, "id": {"type": "integer"}, "title": {"type": "string"}},
}

PHOTO = {
    "type": "object",
    "required": ["albumId", "id", "title", "url", "thumbnailUrl"],
    "properties": {
        "albumId": {"type": "integer"},
        "id": {"type": "integer"},
        "url": {"type": "string"},
        "thumbnailUrl": {"type": "string"},
    },
}

USER_DETAIL = {
    "type": "object",
    "required": ["id", "name", "username", "email", "address", "phone", "website", "company"],
    "properties": {
        "id": {"type": "integer"},
        "email": {"type": "string"},
        "address": {
            "type": "object",
            "required": ["street", "city", "zipcode", "geo"],
            "properties": {"geo": {"type": "object", "required": ["lat", "lng"]}},
        },
        "company": {"type": "object", "required": ["name"]},
    },
}
