import pytest
from job import Job
from job_manager import JobManager

def test_job_manager_construct():
    jm = JobManager()
    assert isinstance(jm, JobManager)
    assert isinstance(jm.get_jobs(), list)
    assert len(jm.get_jobs()) == 0

def test_job_manager_add_job_valid_and_invalid():
    jm = JobManager()
    j = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    j1 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)
    j2 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)

    # Test the add job method.
    jm.add_job(j)
    assert j in jm.get_jobs()

    # Cannot add anny object except job.
    with pytest.raises(TypeError):
        jm.add_job('Not a job')

    # Test the allowance to add jobs that are not exceeding 8 hours of work a day.
    jm.add_job(j1)
    jm.add_job(j2)
    assert (j1 and j2) in jm.get_jobs()

    # Test the prevention of exceeding 8 hours of work a day.
    with pytest.raises(ValueError):
        jm.add_job(j)

def test_job_manager_remove_job_valid_and_invalid():
    jm = JobManager()
    j = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    j1 = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    jm.add_job(j)

    # Test the remove job method.
    jm.remove_job(j1)
    assert len(jm.get_jobs()) == 0

    # Cannot remove any object except job.
    with pytest.raises(TypeError):
        jm.remove_job('Not a job')

    # Cannot remove a non-existent job.
    with pytest.raises(ValueError):
        jm.remove_job(j)

def test_job_manager_edit_job_valid_and_invalid():
    j = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    j1 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)
    j2 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    j_new = Job('Minh', 'Cook', 14.12, '12/11/2025', 3)
    j_not_exist = Job('Alex', 'Assistant', 20.0, '22/12/2025', 5)
    jm = JobManager([j,j1,j2])

    # Test the edit job method.
    jm.edit_job(j,j_new)
    assert len(jm.get_jobs()) == 3
    assert j_new in jm.get_jobs()
    assert j not in jm.get_jobs()

    # Cannot edit any object except job.
    with pytest.raises(TypeError):
        jm.edit_job('Not a job', j1)
        jm.edit_job(j1, 'Not a ob')
        jm.edit_job('Not a job', 'Not a job')

    # Cannot edit non-existent job.
    with pytest.raises(ValueError):
        jm.edit_job(j_not_exist, j)

    # Cannot edit job resulting in exceeding 8 hours of worker a day.
    with pytest.raises(ValueError):
        jm.edit_job(j2, j)

def test_search_by_category():
    j = Job('Minh', 'Cook', 14.12, '12/11/2025', 6)
    j1 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)
    j2 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    jm = JobManager([j,j1,j2])

    # Test the search by category method (if there is and if there is not).
    search = jm.search_by_category('Teaching')
    assert isinstance(search, list)
    assert all(item in search for item in (j1,j2))
    assert j not in search

    search = jm.search_by_category('Cleaning')
    assert search == []

    # Test invalid category (category must be a string)
    with pytest.raises(TypeError):
        search = jm.search_by_category(['Teaching', 'Cook'])

def test_search_by_rate():
    j = Job('Minh', 'Cook', 10.3, '12/11/2025', 6)
    j1 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)
    j2 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    jm = JobManager([j,j1,j2])

    # Test the search by rate method (if there is and if there is not).
    search = jm.search_by_rate(14.12)
    assert isinstance(search, list)
    assert all(item in search for item in (j1,j2))
    assert j not in search

    search = jm.search_by_rate(25.25)
    assert search == []

    # Test invalid rate (rate must be a float)
    with pytest.raises(TypeError):
        search = jm.search_by_rate('14.12')

def test_search_by_name_and_date():
    j = Job('Minh', 'Cook', 10.3, '12/11/2025', 2)
    j1 = Job('Minh', 'Teaching', 12.12, '2/1/2025',2)
    j2 = Job('David', 'Cleaning', 12.12, '2/1/2025',2)
    j3 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    j4 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    jm = JobManager([j,j1,j2,j3,j4])

    # Test the search by name and date method (if there is and if there is not).
    search = jm.search_by_name_and_date('Paul', '12/11/2025')
    assert isinstance(search, list)
    assert all(item in search for item in (j3,j4))
    assert all (item not in search for item in (j,j1,j2))

    search = jm.search_by_name_and_date('David', '20/4/2025')
    assert search == []

    # Test to ensure that both name and date must match completely.
    search = jm.search_by_name_and_date('Minh', '2/1/2025')
    assert isinstance(search, list)
    assert j1 in search
    assert all(item not in search for item in (j,j2,j3,j4))

    # Test invalid name and date (both must be string).
    with pytest.raises(TypeError):
        search = jm.search_by_name_and_date('Minh', 12/11/2025)
        search = jm.search_by_name_and_date(2, '12/11/2025')
        search = jm.search_by_name_and_date(['Minh'], ['12/11/2025'])




