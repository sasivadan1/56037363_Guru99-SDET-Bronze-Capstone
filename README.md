# Guru99 SDET Bronze Capstone

Python 3.10+; Chrome and Edge installed. Open this folder in VS Code. In PowerShell run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

The .env selects both browsers. TestData.xlsx contains one supplied demo credential pair; keep it private and replace it when expired. Five independent test cases run on each browser. Browser remains visible for 15 seconds after each test for manual viewing; change BROWSER_HOLD in .env if needed. No automatic screenshots are generated. HTML and XML reports and logs are in reports/. Live results depend on the website, credentials and browser drivers.
