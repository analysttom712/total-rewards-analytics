from datetime import date

from hello_employee import AS_OF, EARLIEST_HIRE, build_employees
from job_catalog import JOBS


def test_same_seed_same_employees():
    first = build_employees(25)
    second = build_employees(25)
    assert first == second


def test_employee_ids_are_unique():
    employees = build_employees(25)
    ids = []
    for e in employees:
        ids.append(e["employee_id"])
    assert len(ids) == len(set(ids))


def test_salaries_inside_pay_range():
    employees = build_employees(25)
    for e in employees:
        for job in JOBS:
            if job["job_code"] == e["job_code"]:
                assert job["salary_min"] <= e["salary"] <= job["salary_max"]


def test_first_hire_date_is_pinned():
    first = build_employees(1)[0]
    assert first["hire_date"] == date(2019, 5, 4)


def test_hire_dates_inside_as_of_window():
    employees = build_employees(25)
    assert len(employees) == (25)
    for e in employees:
        assert EARLIEST_HIRE <= e["hire_date"] <= AS_OF
