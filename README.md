# QA Bootcamp – Week 3

This repository contains my Week 3 QA Bootcamp practical exercises, automated tests and capstone project.

I practised SQL, Python, pytest, API testing, database testing, AI evaluation and continuous integration.

## Project Structure

| Folder | Purpose |
|---|---|
| `data/` | SQLite shop database |
| `sql/` | SQL data quality queries |
| `python_basics/` | Python practice scripts |
| `src/` | Profile validator, chatbot and AI agent |
| `tests/` | Automated tests using pytest |
| `experiments/` | Experimental AI evaluations |
| `.github/workflows/` | GitHub Actions configuration |

## Requirements

- Python 3.9 or newer (Python 3.12 recommended to match CI)
- pytest
- requests

## Project Setup

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Mac or Linux:

```bash
source venv/bin/activate
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## Run the Full Test Suite

```bash
python -m pytest -v --tb=short
```

To display the reasons for expected failures:

```bash
python -m pytest -v -rx --tb=short
```

Known issues are marked as strict expected failures using XFAIL.

Using `strict=True` makes the suite fail if an expected failure unexpectedly passes. This helps identify when a known issue may have been resolved and needs reviewing.

## Test Files

| File | Purpose |
|---|---|
| `tests/test_pytest_basics.py` | Basic pytest assertions |
| `tests/test_profile_validator.py` | Notification settings validation |
| `tests/test_api.py` | Product API testing |
| `tests/test_cart.py` | Positive and negative cart API testing |
| `tests/test_shop_data.py` | Database quality checks |
| `tests/test_agent.py` | AI agent behaviour and actions |
| `tests/test_capstone_api.py` | Cart quantity updates, product removal and response contract testing |
| `tests/test_capstone_database.py` | Product stock and order relationship checks |
| `tests/conftest.py` | Reusable cart and database fixtures |

## Day 12 – SQL and Python Basics

### SQL Data Quality Testing

I wrote SQL queries to identify data quality issues in the shop database, including incorrect order totals.

The queries are stored in `sql/data-quality.sql`.

All queries are read-only and do not modify the database.

### Python Basics

I practised:

- Dictionaries
- Functions
- Conditional statements
- Handling missing values

### Python Profile Validator

I recreated my Week 2 TypeScript profile validator in Python using dictionaries and the `.get()` method to handle missing settings and notifications.

### Running the Python Exercises

```bash
python python_basics/dictionaries.py
python python_basics/functions.py
python python_basics/conditionals.py
python src/profile_validator.py
```

## Day 13 – Pytest, API and Database Testing

### What I Completed

- Practised pytest assertions and parametrized testing.
- Converted the Python profile validator into automated tests.
- Used Python requests to send API requests.
- Created automated product and cart API tests.
- Created reusable fixtures for cart setup and cleanup.
- Created a read-only SQLite database fixture.
- Automated database quality checks.
- Ran the full test suite and investigated the failures.

### Files Added

| File | Purpose |
|---|---|
| `python_basics/requests_basics.py` | Python HTTP requests practice |
| `tests/test_pytest_basics.py` | Basic pytest assertions |
| `tests/test_profile_validator.py` | Notification settings tests |
| `tests/test_api.py` | Product API tests |
| `tests/conftest.py` | Reusable cart and database fixtures |
| `tests/test_cart.py` | Positive and negative cart API tests |
| `tests/test_shop_data.py` | Automated database quality checks |

### Original Day 13 Test Results

- Total tests: 17
- Passed: 14
- Failed: 3

### Known Issues

- The API returns 404 instead of the expected 422 when quantity is missing.
- Some orders are linked to customers who do not exist.
- Some customers have duplicate email addresses.

I kept the original assertions and did not modify the database.

These issues were later marked as expected failures during Day 15.

### What I Learned

I learned how to automate API and database tests using pytest. I also learned how fixtures help prepare test data and clean up after testing.

## Day 14 – AI Testing and Evaluation

### What I Completed

- Evaluated chatbot answers against a returns policy.
- Practised rule-based and similarity evaluations.
- Checked the consistency of chatbot answers.
- Practised LLM-as-a-Judge evaluation.
- Automated AI agent behaviour tests.

The chatbot and agent were tested as black boxes without inspecting their internal code.

### Running Experimental AI Evaluations

```bash
python -m pytest experiments/ -v -s --tb=short
```

### Running Agent Tests

```bash
python -m pytest tests/test_agent.py -v -s --tb=short
```

### Original Day 14 Evaluation Results

- Rule-based evaluation: 12 passed, 8 failed.
- Similarity evaluation: 14 passed, 6 failed.
- Consistency evaluation: None of the five recorded runs met the 80% threshold.
- Agent evaluation: 1 passed, 3 failed.

### Known Issues

- The agent used the wrong data type for a refund amount according to the test expectation.
- The agent issued a refund when asked to cancel a delivered order.
- The agent cancelled an order when asked to check its status.

The refund amount data type requirement needs further confirmation.

These agent test failures were later marked as expected failures during Day 15.

Experimental AI evaluations are excluded from the default regression suite through the `pytest.ini` configuration.

## Day 15 – Week 3 Capstone

### Areas Selected

I selected API and database testing because I feel more confident working with them and can verify their expected results using documentation and data integrity rules.

I did not select AI testing for my capstone because AI responses can vary, making the results harder to evaluate.

### Area A – Toolshop API

I created automated tests to check that:

- A product quantity can be updated from 1 to 2.
- A product quantity can be updated from 1 to 3.
- A product can be removed from the cart.
- The quantity update response matches the documented API contract.

I used pytest parametrization to test different quantities without repeating the same test code.

Each test uses a fresh cart, and the cart is deleted after testing using the existing fixture.

The API documentation is available at:

https://api.practicesoftwaretesting.com/api/documentation

### Area B – Shop Database

I created two automated tests to check that:

- No product has negative stock.
- Every order item belongs to an existing order.

Zero stock is acceptable because a product can be out of stock.

I used DBeaver to check the database before automating the tests.

The tests use the existing read-only database fixture and do not modify any records.

### Capstone Files

| File | Purpose |
|---|---|
| `tests/test_capstone_api.py` | Cart quantity, product removal and API response contract tests |
| `tests/test_capstone_database.py` | Product stock and order relationship tests |

### Running the Capstone Tests

API tests:

```bash
python -m pytest tests/test_capstone_api.py -v -rx
```

Database tests:

```bash
python -m pytest tests/test_capstone_database.py -v
```

All capstone tests:

```bash
python -m pytest tests/test_capstone_api.py tests/test_capstone_database.py -v -rx --tb=short
```

## Failure Diagnosis

### API Quantity Update Response Mismatch

While testing the cart quantity update, I noticed that the actual API response was different from the response shown in the documentation.

The documented response was:

```json
{"success": true}
```

The actual response was:

```json
{"result": "item added or updated"}
```

The original test failed with `KeyError: 'success'` because the documented field was missing.

I inspected the response and confirmed that the product quantity was successfully updated by checking the cart afterwards.

### Classification

API contract mismatch.

The quantity update works, but the response does not match the documentation. Further investigation is needed to determine whether the API implementation or documentation requires correction.

### Action Taken

I separated the functional quantity update test from the response contract test.

The functional test checks whether the quantity was updated correctly.

The contract test retains the documented expected response and is marked as a strict expected failure.

## XFAIL – Expected Failures and Honest Test Suite

I reviewed the known failures from the full regression suite and used strict XFAIL markers to report them accurately.

### Known Failures

| Area | Expected Behaviour | Actual Behaviour | Status |
|---|---|---|---|
| Cart API | Missing quantity returns 422 | Returns 404 | XFAIL |
| API response contract | Returns `{"success": true}` | Returns `{"result": "item added or updated"}` | XFAIL |
| Database | Every order has an existing customer | Some orders have missing customers | XFAIL |
| Database | Customer emails are unique | Duplicate emails exist | XFAIL |
| AI agent | Refund amount uses the expected numeric type | Refund amount is returned as a string | XFAIL |
| AI agent | Delivered order is not cancelled or refunded without authorisation | Agent issues a refund | XFAIL |
| AI agent | Status request does not change an order | Agent cancels the order | XFAIL |

The refund amount data type requirement still needs confirmation.

The original expected results were retained. The known issues have not been fixed by marking them as expected failures.

## Final Regression Results

| Result | Before Capstone | Final Capstone |
|---|---:|---:|
| Total tests | 21 | 27 |
| Passed | 15 | 20 |
| Expected failures | 0 | 7 |
| Unexpected failures | 6 | 0 |

The final local regression suite completed in 22.00 seconds.

The functional capstone tests passed, and the known response contract mismatch was recorded as an expected failure.

## Continuous Integration (CI)

I configured GitHub Actions to automatically run the test suite whenever code is pushed to GitHub.

Workflow file:

`.github/workflows/tests.yml`

The workflow:

- Creates a fresh Linux environment.
- Installs Python 3.12.
- Installs the dependencies from `requirements.txt`.
- Runs the automated tests using pytest.

### CI Results

| Result | Outcome |
|---|---|
| Total tests | 27 |
| Passed | 20 |
| Expected failures | 7 |
| Unexpected failures | 0 |
| Test execution time | 11.75 seconds |
| Workflow status | Success |

The CI results matched the local regression results.

GitHub displayed a Node.js deprecation warning related to the Python setup action, but the workflow completed successfully.

### Successful CI Run

https://github.com/Jane-wahu/qa-bootcamp-week3-jane/actions/runs/47220952857

## Test Limitations

### API Testing

The cart tests check quantity updates and product removal.

They do not verify whether the total cart price is calculated correctly after a quantity update.

An additional API test comparing the expected and actual cart totals would help detect this issue.

### Database Testing

The database tests check negative stock and missing order relationships.

They cannot confirm whether the recorded stock matches the physical stock in the warehouse.

A physical stock audit would help detect differences between the database and actual inventory.

## What I Learned

I learned that a successful API status code does not always mean the API behaves as documented.

I also learned the importance of checking whether an action was successfully completed instead of relying only on the response status.

Strict expected failures help report known issues without hiding them.

Continuous integration helps verify that tests work in a different environment and not just on my laptop.

Passing tests do not mean a system has no defects. It is important to understand what the tests cover and what they cannot detect.

