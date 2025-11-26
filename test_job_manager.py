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





