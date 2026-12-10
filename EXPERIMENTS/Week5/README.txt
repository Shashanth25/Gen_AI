WEEK 5 - TOKEN ECONOMICS

Files:
- budget.py: token, cost, RPM/TPM, and budget calculator
- test_budget.py: five automated tests
- .env: sample assumptions and illustrative rates/limits
- requirements.txt: Python dependency

Windows / VS Code commands (run from this folder):
1) python -m venv .venv
2) .\.venv\Scripts\Activate.ps1
3) python -m pip install --default-timeout=120 --retries=10 -r requirements.txt
4) python budget.py
5) python -m unittest -v test_budget.py

Expected sample values:
Input tokens/day: 2,400,000
Output tokens/day: 600,000
Total tokens/day: 3,000,000
Daily cost: $1.4400
Monthly cost: $43.20
Peak RPM with margin: 36
Peak TPM with margin: 54,000

Sample prices and quotas are illustrative only. This planner does not make API calls.
