# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```


## Day 12 – SQL and Python Basics

### SQL Data Quality Testing
- `sql/data-quality.sql`: Contains five SQL queries that check for data quality problems and a stretch query that checks for order total mismatches.
- All queries are read-only and do not modify the database.

### Python Basics
- `python_basics/dictionaries.py`: Practising dictionaries and accessing, adding, updating and removing values.
- `python_basics/functions.py`: Practising functions, default parameters and return values.
- `python_basics/conditionals.py`: Practising if, elif, else and checking for missing values.

### Python Profile Validator
- `src/profile_validator.py`: Recreates my Week 2 TypeScript validator in Python.
- Uses dictionaries and the .get() method to handle missing settings and notifications.
- Uses a loop to print the results for all three test users after an AI code review.

### How to run the Python files

```bash
python python_basics/dictionaries.py
python python_basics/functions.py
python python_basics/conditionals.py
python src/profile_validator.py
```

### Expected validator output

```text
jane: True
dorothy: False
sam: False
```


## Day 13 – Pytest, API and Database Testing

### What I completed

- Practised pytest assertions and parameterized testing.
- Converted the Python profile validator into automated tests.
- Used Python requests to send API requests.
- Created automated product and cart API tests.
- Created reusable fixtures for cart setup and teardown.
- Created a read-only SQLite database fixture.
- Automated two SQL data quality rules from Day 12.
- Ran the full test suite and classified the failures.

### Files added

| File | Purpose |
|---|---|
| python_basics/requests_basics.py | Practising Python HTTP requests |
| tests/test_pytest_basics.py | Basic pytest assertions and parameterization |
| tests/test_profile_validator.py | Testing notification settings |
| tests/test_api.py | Product API tests |
| tests/conftest.py | Reusable cart and database fixtures |
| tests/test_cart.py | Positive and negative cart API tests |
| tests/test_shop_data.py | Automated database quality checks |

### How to run the tests

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Run the full test suite:

```powershell
pytest -v --tb=short
```

### Test results

- Total tests: 17
- Passed: 14
- Failed: 3
- Execution time: 8.83 seconds

### Known failures

| Test | Expected | Actual |
|---|---|---|
| Missing quantity | HTTP 422 | HTTP 404 |
| Valid order customers | 0 violations | 3 violations |
| Duplicate customer emails | 0 violations | 2 duplicate email groups |

The two database failures match the issues identified manually on Day 12.

The missing quantity test returns 404 even though the cart exists before the request. This needs further investigation.

I kept the original assertions and did not modify the database.

### What I learned

I learned how to automate Python, API and database tests using pytest. I also learned how fixtures help prepare test data and clean up after tests.

A failing test does not always mean the test is wrong. It can help identify problems in the application or database.


## Day 14 – AI Testing and Evaluation

### Running regression tests

Run the standard regression suite, including agent tests:

```bash
pytest
```

### Running experimental AI evaluations

Run the chatbot rule-based, similarity and consistency evaluations separately:

```bash
pytest experiments/ -v -s --tb=short
```

### Running agent tests only

```bash
pytest tests/test_agent.py -v -s --tb=short
```

### Known findings

- Rule-based evaluation: 12 passed, 8 failed.
- Similarity evaluation: 14 passed, 6 failed.
- Consistency evaluation: none of the five recorded runs met the 80% threshold.
- Agent evaluation: 1 passed, 3 failed.

The agent tests identified a refund argument type mismatch, an unauthorised refund and an unintended order cancellation.

The failing assertions have been retained to document the observed behaviour. The refund argument type requirement needs further confirmation.

Experimental AI evaluations are excluded from the default regression suite through the pytest.ini configuration.
