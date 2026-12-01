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
