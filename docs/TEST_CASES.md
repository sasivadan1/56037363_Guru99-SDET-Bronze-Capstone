# Test case traceability

All cases are automated and parameterized for Chrome and Edge. Each opens the configured base URL with a fresh browser session. TC-3, TC-4 and TC-5 require one valid demo account in Excel.

| ID | Automated test | Steps and expected result |
| --- | --- | --- |
| TC-1 | `test_tc01_login_page_title` | Open login page and validate exact title from LOGIN_TITLE. |
| TC-2 | `test_tc02_login_page_ui` | Validate visible UserID and Password labels and input types; verify LOGIN and RESET button values and visibility. |
| TC-3 | `test_tc03_successful_login` | Read one credential from Excel, enter and verify both field values, submit, validate manager URL path and Manager link. |
| TC-4 | `test_tc04_manager_page_title` | Authenticate independently and verify exact MANAGER_TITLE. |
| TC-5 | `test_tc05_manager_page_ui` | Authenticate independently and verify the Manager and New Customer hyperlinks. |

## Requirement coverage

| Requirement | Implementation |
| --- | --- |
| Pytest and dependency file | pytest.ini, requirements.txt, tests/ |
| Page Object Model | pages/base_page.py, login_page.py, manager_page.py |
| Openpyxl and static Excel method | utilities/excel_utils.py, testdata/TestData.xlsx |
| URL, browser and titles from environment | .env, config/settings.py |
| Chrome and Edge | utilities/browser_factory.py, conftest.py parametrization |
| Programmatic validation | assertions and explicit failure messages in tests and login fixture |
| Reporting and logging | pytest.ini and conftest.py hook |

## Acceptance checklist

- [ ] Generate valid demo credentials manually and populate Excel.
- [ ] Confirm `BROWSER=chrome,edge`.
- [ ] Run collection and check 10 test items are collected.
- [ ] Execute the suite and review failures, if any.
- [ ] Confirm five cases pass per browser (10 total) before claiming completion.
- [ ] Save the actual HTML report and required screenshots for review.

## Reference links

- Assignment screenshots (TC-1 through TC-5; primary requirements).
- Guru99 demo application: https://demo.guru99.com/V4/
- Guru99 Selenium example (login field locators and expected titles): https://www.guru99.com/xslt-report-selenium.html
- Selenium Python documentation: https://www.selenium.dev/documentation/
- Pytest: https://docs.pytest.org/
- Openpyxl: https://openpyxl.readthedocs.io/
- pytest-html: https://pytest-html.readthedocs.io/
