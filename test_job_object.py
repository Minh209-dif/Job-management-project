"""
test_job_object.py

This module defines several test cases for the job object class.
It tests every function in the job object and points out which
cases will lead to error. This module uses pytest to carry out
the test.
"""
import pytest
from job import Job

def test_good_job():
    # Define a job
    j1 = Job('Minh','Teaching',14.12, '12/11/2025', 6)

    # Test the job attribute
    assert isinstance(j1,Job)
    assert j1.__str__() == 'Job("Minh", "Teaching", 14.12, "12/11/2025", 6)'
    assert j1.__repr__() == 'Job("Minh", "Teaching", 14.12, "12/11/2025", 6)'


def test_job_getter():
    j1 = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    # Test all the getter in the job object.
    assert j1.get_name() == 'Minh'
    assert j1.get_category() == 'Teaching'
    assert j1.get_rate() ==14.12
    assert j1.get_date() == '12/11/2025'
    assert j1.get_hours() == 6


def test_equality_and_hashing():
    j1 = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    j2 = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    j3 = Job('Paul', 'Assistant', 15.25, '23/10/2025', 5)

    # Equality check
    assert j1 == j2
    assert j1 != j3

    # Hashing check
    assert hash(j1) == hash(j2)
    assert hash(j1) != hash(j3)

    # Set check
    s = {j1, j2, j3}
    assert len(s) == 2

    # Dictionary check (overwrite the value since same key)
    dict =  {j1:'Job 1'}
    dict[j2] = 'Job 2'
    # If keys are equal, j1 and j2 map to the same value
    assert len(dict) == 1
    assert dict[j1] == 'Job 2'


@pytest.mark.parametrize('x, expected',[
    (dict(name=12, category='Teaching', rate=14.12, date='12/11/2025', hours=6), TypeError),
    (dict(name='Minh', category=23, rate=14.12, date='12/11/2025', hours=6), TypeError),
    (dict(name='Minh', category='Teaching', rate='14.12', date='12/11/2025', hours=6),TypeError),
    (dict(name='Minh', category='Teaching', rate=14.12, date=12/11/2025, hours=6), TypeError),
    (dict(name='Minh', category='Teaching', rate=14.12, date='12/11/2025', hours='6'), TypeError),
    (dict(name='Minh', category='Teaching', rate=-13.12, date='12/11/2025', hours=6), ValueError),
    (dict(name='Minh', category='Teaching', rate=14.12, date='12/11/2025', hours=-6), ValueError),
    (dict(name='Minh', category='Teaching', rate=14.12, date='12/11/2025', hours=8), ValueError)
    ])
def test_invalid_job(x, expected):
    # Test invalid job creation. This should raise error.
    with pytest.raises(expected):
        assert Job(**x)



def main():
    test_good_job()
    test_job_getter()
    test_invalid_job()
    test_equality_and_hashing()
if __name__ == '__main__':
    main()


