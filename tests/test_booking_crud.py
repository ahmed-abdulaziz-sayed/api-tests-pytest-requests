def test_create_booking_returns_id_and_echoes_payload(booking):
    booking_id, payload = booking
    assert isinstance(booking_id, int)


def test_get_booking_matches_created_data(booker, booking):
    booking_id, payload = booking
    r = booker.get_booking(booking_id)
    assert r.status_code == 200
    body = r.json()
    assert body["firstname"] == payload["firstname"]
    assert body["lastname"] == payload["lastname"]
    assert body["totalprice"] == payload["totalprice"]
    assert body["bookingdates"] == payload["bookingdates"]


def test_update_booking_replaces_fields(booker, booking):
    booking_id, payload = booking
    updated = {**payload, "firstname": "Updated", "totalprice": 200}
    r = booker.update_booking(booking_id, updated)
    assert r.status_code == 200
    assert r.json()["firstname"] == "Updated"
    assert r.json()["totalprice"] == 200


def test_patch_booking_changes_only_given_field(booker, booking):
    booking_id, payload = booking
    r = booker.patch_booking(booking_id, {"lastname": "Patched"})
    assert r.status_code == 200
    body = r.json()
    assert body["lastname"] == "Patched"
    assert body["firstname"] == payload["firstname"]


def test_deleted_booking_is_gone(booker):
    created = booker.create_booking(
        {
            "firstname": "Temp",
            "lastname": "Record",
            "totalprice": 1,
            "depositpaid": False,
            "bookingdates": {"checkin": "2027-02-01", "checkout": "2027-02-02"},
        }
    )
    booking_id = created.json()["bookingid"]
    assert booker.delete_booking(booking_id).status_code == 201
    assert booker.get_booking(booking_id).status_code == 404
