
# QA Bootcamp – Week 3

This repository contains my Week 3 QA Bootcamp practical exercises, automated tests and capstone project.

I practised SQL, Python, pytest, API testing, database testing and AI evaluation.

## Project Structure

| Folder | Purpose |
|---|---|
| `data/` | SQLite shop database |
| `sql/` | SQL data quality queries |
| `python_basics/` | Python practice scripts |
| `src/` | Profile validator, chatbot and AI agent |
| `tests/` | Automated tests using pytest |
| `experiments/` | Experimental AI evaluations |

## Requirements

- Python 3.9 or newer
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

Some tests are expected to fail because of previously identified issues. These failures have been retained for investigation.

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

- Practised pytest assertions and parameterized testing.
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

### Test Results

- Total tests: 17
- Passed: 14
- Failed: 3

### Known Issues

- The API returns 404 instead of the expected 422 when quantity is missing.
- Some orders are linked to customers who do not exist.
- Some customers have duplicate email addresses.

I kept the original assertions and did not modify the database.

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

### Evaluation Results

- Rule-based evaluation: 12 passed, 8 failed.
- Similarity evaluation: 14 passed, 6 failed.
- Consistency evaluation: None of the five recorded runs met the 80% threshold.
- Agent evaluation: 1 passed, 3 failed.

### Known Issues

- The agent used the wrong data type for a refund amount according to the test expectation.
- The agent issued a refund when asked to cancel a delivered order.
- The agent cancelled an order when asked to check its status.

The refund amount data type requirement needs further confirmation.

Experimental AI evaluations are excluded from the default regression suite through the pytest.ini configuration.

## Day 15 – Week 3 Capstone

### Areas Selected

I selected API and database testing because I feel more confident working with them and can easily verify their expected results.

I did not select AI testing for my capstone because AI responses can vary, making the results harder to evaluate.

### Area A – Toolshop API

I created automated tests to check that:

- A product quantity can be updated from 1 to 2.
- A product quantity can be updated from 1 to 3.
- A product can be removed from the cart.

I used pytest parametrization to test different quantities without repeating the same test code.

Each test uses a fresh cart, and the cart is deleted after testing using the existing fixture.

### Area B – Shop Database

I created two automated tests to check that:

- No product has negative stock.
- Every order item belongs to an existing order.

I used DBeaver to check the database before automating the tests.

The tests use the existing read-only database fixture and do not modify any records.

### Capstone Files

| File | Purpose |
|---|---|
| `tests/test_capstone_api.py` | Cart quantity and product removal tests |
| `tests/test_capstone_database.py` | Product stock and order relationship tests |

### Running the Capstone Tests

API tests:

```bash
python -m pytest tests/test_capstone_api.py -v
```

Database tests:

```bash
python -m pytest tests/test_capstone_database.py -v
```

All capstone tests:

```bash
python -m pytest tests/test_capstone_api.py tests/test_capstone_database.py -v --tb=short
```

### Issue Encountered

While testing the cart quantity update, I noticed that the actual API response was different from the response shown in the documentation.

The documented response was:

```json
{"success": true}
```

The actual response was:

```json
{"result": "item added or updated"}
```

I updated the functional test to check the actual response and confirmed that the product quantity was successfully updated.

The difference between the documentation and the actual response remains a finding.

### Capstone Results

- API tests: 3 passed in 12.09 seconds.
- Combined API and database tests: 5 passed in 11.56 seconds.

### Full Regression Results

| Result | Before Capstone | After Capstone |
|---|---:|---:|
| Total tests | 21 | 26 |
| Passed | 15 | 20 |
| Failed | 6 | 6 |

The full regression suite completed in 18.19 seconds.

All five new capstone test cases passed. The same six previously identified failures were still present.

No new test failures were introduced.

### What I Learned

I learned that it is important to check what the API actually returns instead of relying only on the documentation.

I also learned the importance of checking whether an action was successfully completed instead of only checking the response status.

Running the previous tests alongside my new tests helped me confirm that no new failures were introduced.

I ran the tests myself, checked the actual results and captured screenshots as evidence.


