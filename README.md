# QloApps Selenium Automated Testing

This project is a starter implementation for five QloApps automated scenarios:
- AT-QLO-01 Update customer personal information
- AT-QLO-02 Search rooms using valid dates
- AT-QLO-03 Verify cart total calculation
- AT-QLO-04 Create a room type
- AT-QLO-05 Verify Personal Information Update with Invalid First Name


## 1. Requirements
- Python 3.10+
- Google Chrome
- Accessible QloApps test installation
- Customer and administrator test accounts

Selenium Manager normally obtains the matching browser driver automatically.

## 2. Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```
Edit `.env` with your actual test URL and test account credentials.

## 3. Configure locators
Open `locators.py`. Inspect every required element in your own QloApps version
using Chrome DevTools (right-click element > Inspect). Replace all
`REPLACE_...` CSS selector placeholders with actual selectors.

Do not assume the sample date input, room booking, cart or admin workflows
match every QloApps installation. Adapt those steps after inspecting the UI.

## 4. Run
Run all:
```bash
pytest -v
```
Run one scenario:
```bash
pytest tests/test_AT_QLO_01_profile.py -v
```
Generate HTML report:
```bash
pytest -v --html=reports/automation_report.html --self-contained-html
```

## 5. Evidence
- Screenshots: `screenshots/`
- Execution log: `logs/automation.log`
- HTML report: `reports/`

Failed tests are automatically screenshotted when the test call fails.

## 6. Important implementation notes
- Date fields may use a JavaScript calendar. If so, replace `send_keys()` with
  the actual calendar interaction.
- Cart total formula must match the actual QloApps pricing rules, including
  nights, quantity, taxes, fees, discounts and rounding.
- Room features may be multiple checkboxes. Configure the locator and
  selection rules for the intended feature set.
- The invalid-date test must assert the validation behaviour actually observed
  in your QloApps build.
- A failed Selenium script is not automatically an application defect.
  First rule out locator, timing, test-data and environment problems.
- Use only a dedicated test environment and non-sensitive test accounts.
- Do not commit `.env` or real credentials to source control.

## 7. Limitations
The scripts depend on stable UI locators and test data. UI changes may require
locator maintenance. Search outcomes depend on availability and date data.
The selected scenarios do not replace the full manual test suite.
