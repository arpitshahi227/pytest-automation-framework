pip install -r requirements.txt
pytest tests/ui_tests/ --html=reports/ui_report.html
pytest tests/api_tests/ --html=reports/api_report.html
