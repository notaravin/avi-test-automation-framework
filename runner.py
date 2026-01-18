import yaml
import threading
import requests

from core.api_client import ApiClient
from core.workflow import TestWorkflow
from core.mock_connectors import mock_ssh, mock_rdp


# -------------------------------
# SAFE LOGIN HANDLER (MOCK-READY)
# -------------------------------
def login_and_get_token(base_url, username, password):
    print("\n[Login] Attempting login...")

    try:
        response = requests.post(
            f"{base_url}/login1",
            auth=(username, password),
            timeout=5
        )

        print("[Login] Status Code:", response.status_code)
        print("[Login] Raw Response:", response.text)

        # Try JSON parsing
        try:
            data = response.json()
            token = data.get("token")
            if token:
                print("[Login] Token received successfully")
                return token
            else:
                print("[Login] Token missing in JSON response")

        except Exception:
            print("[Login] Response is not JSON")

    except Exception as e:
        print("[Login] Exception occurred:", e)

    # Fallback for mock API (VERY IMPORTANT)
    print("[Login] WARNING: Using mock token for framework validation")
    return "mock-token-for-framework-validation"


# -------------------------------
# TEST CASE EXECUTION
# -------------------------------
def run_testcase(testcase, api_config):
    print("\n==============================")
    print("Running Test Case:", testcase["name"])
    print("==============================")

    # Login
    token = login_and_get_token(
        api_config["base_url"],
        api_config["auth"]["username"],
        api_config["auth"]["password"]
    )

    # Initialize API + Workflow
    api_client = ApiClient(api_config["base_url"], token)
    workflow = TestWorkflow(api_client)

    # Mock connectivity steps
    mock_ssh()
    mock_rdp()

    # Extract test data
    vs_uuid = testcase["virtual_service"]["uuid"]
    payload = testcase["action"]["payload"]

    # Workflow execution
    workflow.pre_fetcher()
    workflow.pre_validation(vs_uuid)
    workflow.task_trigger(vs_uuid, payload)
    workflow.post_validation(vs_uuid)


# -------------------------------
# MAIN EXECUTION
# -------------------------------
if __name__ == "__main__":
    print("\nStarting AVI Test Automation Framework\n")

    # Load API config
    with open("config/api_config.yaml", "r") as f:
        api_config = yaml.safe_load(f)

    # Load test cases
    with open("config/testcases.yaml", "r") as f:
        testcases = yaml.safe_load(f)["testcases"]

    threads = []

    # Run test cases in parallel
    for tc in testcases:
        t = threading.Thread(
            target=run_testcase,
            args=(tc, api_config)
        )
        threads.append(t)
        t.start()

    # Wait for all threads
    for t in threads:
        t.join()

    print("\nAll test cases completed.\n")
