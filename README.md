## Python Test Automation Framework – Task 1

### Overview
This framework demonstrates a modular, configuration-driven Python automation framework
interacting with a mock Load Balancer API.

### Key Features
- YAML-based configuration
- Modular workflow stages
- Parallel test execution
- Mock SSH and RDP components
- Graceful handling of mock API limitations

### Mock API Limitation Note
The provided mock API does not expose resource discovery endpoints (list or search).
It only supports UUID-based Virtual Service operations.

Therefore, this framework assumes a known Virtual Service UUID and focuses on:
- Automation structure
- Workflow execution
- API interaction patterns
- Error handling

### How to Run
```bash
pip install -r requirements.txt
python runner.py
