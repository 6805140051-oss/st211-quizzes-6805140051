from pathlib import Path
import csv, pytest
from lab05_validate import is_valid_login


def load_login_cases():
    cases = []
    with Path(__file__).with_name("logins.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):  # reads header row as dict keys
            expected = row["valid"] == "True"  # convert string to bool
            cases.append((row["username"], row["password"], expected))
    return cases


@pytest.mark.parametrize("username,password,expected", load_login_cases())
def test_login_validation(username, password, expected):
    assert is_valid_login(username, password) == expected
