import requests


class ApiClient:
    def __init__(self, base_url, token):
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json"
        }

    def get(self, endpoint):
        response = requests.get(self.base_url + endpoint, headers=self.headers)
        try:
            return response.json()
        except Exception:
            return {"error": "Non-JSON response", "status_code": response.status_code}

    def put(self, endpoint, payload):
        response = requests.put(
            self.base_url + endpoint,
            headers=self.headers,
            json=payload
        )
        try:
            return response.json()
        except Exception:
            return {"error": "Non-JSON response", "status_code": response.status_code}
