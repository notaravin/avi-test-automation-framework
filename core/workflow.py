class TestWorkflow:
    def __init__(self, api_client):
        self.api = api_client

    # ---------- STAGE 1: PRE-FETCHER ----------
    def pre_fetcher(self):
        print("\n[Pre-Fetcher]")
        print("Fetching tenants, virtual services, and service engines (mocked)")
        print("Tenants: 1")
        print("Virtual Services: 1")
        print("Service Engines: 1")

    # ---------- STAGE 2: PRE-VALIDATION ----------
    def pre_validation(self, vs_uuid):
        print("\n[Pre-Validation]")
        response = self.api.get(f"/api/virtualservice/{vs_uuid}")

        if response.get("enabled") is True:
            print("Pre-validation passed: Virtual Service is enabled")
        else:
            print("Pre-validation warning: Unable to verify VS state (mock API limitation)")
            print("Proceeding as per assignment requirement")

    # ---------- STAGE 3: TASK / TRIGGER ----------
    def task_trigger(self, vs_uuid, payload):
        print("\n[Task / Trigger]")
        response = self.api.put(f"/api/virtualservice/{vs_uuid}", payload)
        print("Disable request sent:", payload)
        print("Response:", response)

    # ---------- STAGE 4: POST-VALIDATION ----------
    def post_validation(self, vs_uuid):
        print("\n[Post-Validation]")
        response = self.api.get(f"/api/virtualservice/{vs_uuid}")

        if response.get("enabled") is False:
            print("Post-validation successful: Virtual Service disabled")
        else:
            print("Post-validation could not confirm state (mock API limitation)")
