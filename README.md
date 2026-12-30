# ST211 · Automated Software Testing
Student ID 6805140051
## Group Work

**Team Name:** Stratofortress

### 1. Lab 04 – Group Assignment
[View Group Work](https://github.com/BrianHobbies/lab04--group-Stratofortress-)

### 2. ST211 Midterm – Bookstore QA
[View Group Work](https://github.com/BrianHobbies/st211-midterm--Stratofortress)

---
Lab exercises adapted from the 192-211 slides, including the existing custom-ID example. AI assistance was used to organize files, implement examples and tests, and run checks. Some demonstrations are combined.

## [Quiz 01](test_solution.py) · Roman numeral conversion
Run `python -m pytest test_solution.py -v` from the repository root. The assumed range is 1–3999. The parser accepts uppercase and lowercase ASCII Roman numerals and rejects nonstandard spellings and whitespace.

| Lab | Test files | Exercises |
| --- | --- | --- |
| 01 | test_lab01_*.py | Discovery, calculator, corrected failure and exceptions |
| 02 | test_lab02_*.py | Bank accounts, independent tests, grade cutoffs, input validation |
| 03 | test_lab03_*.py | Collections, float comparisons, shopping cart, markers, skip and xfail |
| 04 | test_lab04_*.py and conftest.py | Shared fixtures, scope, teardown and factories |
| 05 | test_lab05_*.py | Parameter sets, IDs, fixtures, JSON and CSV |
| 06 | test_lab06_mocking.py | Weather, email, payments, retries, time and call verification |
| 07 | test_lab07_*.py | Shipping, access decisions, line and branch coverage |

## Run from the repository root
Use Python 3.12 in a fresh virtual environment.

```sh
python -m pip install -r requirements.txt
python -m pytest -q
python -m pytest -v -k lab05
python -m pytest --cov=lab07_access --cov=lab07_shipping --cov=lab07_utils --cov-branch --cov-report=term-missing --cov-report=html --cov-fail-under=80
```

Open htmlcov/index.html after the coverage run. Coverage here measures only the three Lab 07 modules.

The examples deliberately demonstrate one skipped test, two expected failures and one unexpected pass on Linux. The hosts-file check may also skip on other systems. The CSV contains fictional sample inputs. No external payment or email service is used.
