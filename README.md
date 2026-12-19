# QloApps Selenium Automated Testing

This project implements automated functional testing for the QloApps
hotel booking system using Python, Selenium WebDriver and pytest.

The automated testing covers four functional modules:

### 1. Personal Information Module (PIM)
- First name and last name validation
- Email address validation
- Phone number validation
- Social Title validation
- Date of birth validation
- Current password and new password validation
- Password confirmation validation
- Personal information update and Save functionality

### 2. Room Search Module (RM)
- Hotel destination validation
- Room sorting by price
- Amenities filtering
- Service add-on calculation
- Check-in and check-out date validation
- Number of adults validation
- Number of children and child age validation
- Price range filtering
- Complete room search form validation

### 3. Cart Module
- Room quantity verification
- Room price verification
- Tax calculation
- Convenience fee calculation
- Total price calculation
- Shopping cart functionality

### 4. Room Type Management Module
- Room type creation
- Room type name and property validation
- Adult and child capacity validation
- Total number of rooms validation
- Base price and final price validation
- Room type status and visibility
- Advance payment configuration

## 1. Requirements

- Python 3.10 or above
- Google Chrome
- Accessible QloApps test installation
- Customer test accounts
- Administrator test account
- Selenium WebDriver
- pytest
- pytest-html
- python-dotenv

Selenium Manager normally obtains the compatible browser driver
automatically.

## 2. Setup

Clone the GitHub repository and open the project folder in
Visual Studio Code.

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks the activation script, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```powershell
pip install -r requirements.txt
```

Create the environment configuration file from `.env.example`,
if provided:

```powershell
copy .env.example .env
```

Configure `.env` with the actual QloApps URL and required
test account credentials.

Ensure that the QloApps system is running before executing
the automated test scripts.

## 3. Configure Locators

The automation scripts use Selenium locators to identify and
interact with QloApps web elements.

Review the locators and update them if necessary according
to the QloApps version and test environment.

Chrome DevTools can be used to inspect web elements and
identify their attributes, including:

- ID
- Name
- Class name
- CSS selector
- XPath

Changes to the QloApps user interface may require updates
to the existing locators.

## 4. Run Automated Testing

### Run all automated test cases

```powershell
pytest -v
```

### View all available test cases

```powershell
pytest --collect-only -q
```

### Run a specific test file

For example, run the Personal Information Module:

```powershell
pytest tests/test_TC_PIM.py -v
```

To test another module, specify its corresponding Python
test file.

### Generate an HTML testing report

```powershell
pytest -v --html=reports/automation_report.html --self-contained-html
```

### Generate HTML and XML testing reports

```powershell
pytest -v --html=reports/automation_report.html --self-contained-html --junitxml=reports/results.xml
```

## 5. Testing Evidence

Automated testing evidence is stored in the corresponding
project directories:

- Screenshots: `screenshots/`
- Execution logs: `logs/`
- Automated testing reports: `reports/`

The generated evidence supports the verification of test
execution results and the identification of potential defects.

Test results are classified as:

- **Pass:** The actual result matches the expected result.
- **Fail:** The actual result does not match the expected result.
- **Skipped/Blocked:** The test cannot proceed due to missing
  test data, configuration or required preconditions.

## 6. Testing Approach

This project applies black-box functional testing to verify
QloApps functionality through its web-based user interface.

The automated test scripts are developed based on the
designed test cases, including relevant testing techniques
such as:

- Equivalence Partitioning (EP)
- Boundary Value Analysis (BVA)
- Decision Table Testing (DTT)

Both positive and negative test scenarios are included to
verify that valid inputs are accepted and invalid inputs
are handled appropriately.

## 7. Important Implementation Notes

- Ensure that QloApps is accessible before executing the tests.
- Use dedicated customer and administrator test accounts.
- Ensure that relevant hotel, room type and availability
  data exist before executing room-related tests.
- Cart calculations must follow the configured QloApps
  pricing rules, including taxes, fees and applicable charges.
- Dedicated test accounts may be required for password
  modification and specific profile validation scenarios.
- A failed automated test does not necessarily indicate
  a system defect. Locator, timing, test data and environment
  issues should be investigated before reporting a defect.
- Do not commit the `.env` file or actual account credentials
  to GitHub.
- Review screenshots and reports for sensitive information
  before uploading them.

## 8. Limitations

The automated testing scripts depend on stable web element
locators, available test data and the QloApps configuration.

Changes in the user interface, hotel availability, room
prices or system configuration may affect test execution
results.

Some test cases may require specific account configurations
or system preconditions before they can be executed.

The automated test suite covers selected functional test
cases and does not completely replace manual testing,
exploratory testing or other software testing activities.

## 9. Project Information

- Course: STIWK3024 Software Testing and Quality Assurance
- Semester: A261
- Group: 13
- System Under Test: QloApps Hotel Booking System
- Programming Language: Python
- Automation Tool: Selenium WebDriver
- Testing Framework: pytest