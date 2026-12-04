import requests


class BookerClient:
    """Thin client for the restful-booker demo API."""

    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
        self.timeout = 20

    def authenticate(self, username, password):
        r = self.session.post(f"{self.base_url}/auth", json={"username": username, "password": password}, timeout=self.timeout)
        r.raise_for_status()
        token = r.json()["token"]
        self.session.headers["Cookie"] = f"token={token}"

    def create_booking(self, payload):
        return self.session.post(f"{self.base_url}/booking", json=payload, timeout=self.timeout)

    def get_booking(self, booking_id):
        return self.session.get(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)

    def update_booking(self, booking_id, payload):
        return self.session.put(f"{self.base_url}/booking/{booking_id}", json=payload, timeout=self.timeout)

    def patch_booking(self, booking_id, payload):
        return self.session.patch(f"{self.base_url}/booking/{booking_id}", json=payload, timeout=self.timeout)

    def delete_booking(self, booking_id):
        return self.session.delete(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)
