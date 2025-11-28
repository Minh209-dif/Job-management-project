"""
test_job_manager.py

This module defines several test cases for the job manager class.
It tests every function in the job manager and points out which cases
will lead to error. This module used pytest to carry out all the test.
"""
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
    j1 = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    j2 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)
    j3 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)

    # Test the add job method.
    jm.add_job(j1)
    assert j1 in jm.get_jobs()

    # Cannot add anny object except job.
    with pytest.raises(TypeError):
        jm.add_job('Not a job')

    # Test the allowance to add jobs that are not exceeding 8 hours of work a day.
    jm.add_job(j2)
    jm.add_job(j3)
    assert (j2 and j3) in jm.get_jobs()

    # Test the prevention of exceeding 8 hours of work a day.
    with pytest.raises(ValueError):
        jm.add_job(j1)


def test_job_manager_remove_job_valid_and_invalid():
    jm = JobManager()
    j1 = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    j2 = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    jm.add_job(j1)

    # Test the remove job method.
    jm.remove_job(j2)
    assert len(jm.get_jobs()) == 0

    # Cannot remove any object except job.
    with pytest.raises(TypeError):
        jm.remove_job('Not a job')

    # Cannot remove a non-existent job.
    with pytest.raises(ValueError):
        jm.remove_job(j1)


def test_job_manager_edit_job_valid_and_invalid():
    j1 = Job('Minh', 'Teaching', 14.12, '12/11/2025', 6)
    j2 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)
    j3 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    j_new = Job('Minh', 'Cook', 14.12, '12/11/2025', 3)
    j_not_exist = Job('Alex', 'Assistant', 20.0, '22/12/2025', 5)
    jm = JobManager([j1,j2,j3])

    # Test the edit job method.
    jm.edit_job(j1,j_new)
    assert len(jm.get_jobs()) == 3
    assert j_new in jm.get_jobs()
    assert j1 not in jm.get_jobs()

    # Cannot edit any object except job.
    with pytest.raises(TypeError):
        jm.edit_job('Not a job', j1)
        jm.edit_job(j2, 'Not a job')
        jm.edit_job('Not a job', 'Not a job')

    # Cannot edit non-existent job.
    with pytest.raises(ValueError):
        jm.edit_job(j_not_exist, j2)

    # Cannot edit job resulting in exceeding 8 hours of worker a day.
    with pytest.raises(ValueError):
        jm.edit_job(j2, j1)


def test_search_by_category():
    j1 = Job('Minh', 'Cook', 14.12, '12/11/2025', 6)
    j2 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)
    j3 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    jm = JobManager([j1,j2,j3])

    # Test the search by category method (if there is and if there is not).
    search = jm.search_by_category('Teaching')
    assert isinstance(search, list)
    assert all(item in search for item in (j2,j3))
    assert j1 not in search

    search = jm.search_by_category('Cleaning')
    assert search == []

    # Test invalid category (category must be a string)
    with pytest.raises(TypeError):
        jm.search_by_category(['Teaching', 'Cook'])


def test_search_by_rate():
    j1 = Job('Minh', 'Cook', 10.3, '12/11/2025', 6)
    j2 = Job('David', 'Teaching', 14.12, '12/11/2025', 3)
    j3 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    jm = JobManager([j1,j2,j3])

    # Test the search by rate method (if there is and if there is not).
    search = jm.search_by_rate(14.12)
    assert isinstance(search, list)
    assert all(item in search for item in (j2,j3))
    assert j1 not in search

    search = jm.search_by_rate(25.25)
    assert search == []

    # Test invalid rate (rate must be a float)
    with pytest.raises(TypeError):
        jm.search_by_rate('14.12')


def test_search_by_name_and_date():
    j1 = Job('Minh', 'Cook', 10.3, '12/11/2025', 2)
    j2 = Job('Minh', 'Teaching', 12.12, '2/1/2025',2)
    j3 = Job('David', 'Cleaning', 12.12, '2/1/2025',2)
    j4 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    j5 = Job('Paul', 'Teaching', 14.12, '12/11/2025', 3)
    jm = JobManager([j1,j2,j3,j4,j5])

    # Test the search by name and date method (if there is and if there is not).
    search = jm.search_by_name_and_date('Paul', '12/11/2025')
    assert isinstance(search, list)
    assert all(item in search for item in (j4,j5))
    assert all (item not in search for item in (j1,j2,j3))

    search = jm.search_by_name_and_date('David', '20/4/2025')
    assert search == []

    # Test to ensure that both name and date must match completely.
    search = jm.search_by_name_and_date('Minh', '2/1/2025')
    assert isinstance(search, list)
    assert j2 in search
    assert all(item not in search for item in (j1,j3,j4,j5))

    # Test invalid name and date (both must be string).
    with pytest.raises(TypeError):
        jm.search_by_name_and_date('Minh', 12/11/2025)
        jm.search_by_name_and_date(2, '12/11/2025')
        jm.search_by_name_and_date(['Minh'], ['12/11/2025'])


def test_total_cost_per_name():
    j1 = Job('Minh', 'Teaching', 13.58, '12/11/2025', 4)
    j2 = Job('Paul', 'Teaching', 13.58, '12/11/2025', 4)
    j3 = Job('Paul', 'Cook', 13.58, '12/11/2025', 4)
    j4 = Job('Paul', 'Cook', 12.10, '2/2/2025', 4)
    jm = JobManager([j1,j2,j3,j4])

    # Test the total cost per name (if there is name and there is not)
    total_cost = jm.get_total_cost_per_name(['Minh','Paul','David'])
    assert isinstance(total_cost, dict)
    assert total_cost == {'Minh':54.32, 'Paul': 157.04}
    assert total_cost['Minh'] == 54.32
    assert total_cost['Paul'] == 157.04
    assert len(total_cost) == 2

    total_cost = jm.get_total_cost_per_name(['David'])
    assert total_cost == {}

    # Test invalid input (must be a list of string)
    with pytest.raises(TypeError):
        jm.get_total_cost_per_name(('Minh','Paul'))
        jm.get_total_cost_per_name('Minh')
        jm.get_total_cost_per_name(['Minh', 12])


def test_category_count_per_name():
    j1 = Job('Minh', 'Teaching', 13.58, '12/11/2025', 4)
    j2 = Job('Paul', 'Teaching', 13.58, '12/11/2025', 4)
    j3 = Job('Paul', 'Cook', 13.58, '12/11/2025', 4)
    j4 = Job('Paul', 'Cook', 12.10, '2/2/2025', 4)
    jm = JobManager([j1,j2,j3,j4])
    category_count = jm.get_category_count_per_name()

    # Test the function counting the category per name
    assert isinstance(category_count,dict)
    assert  category_count== {'Minh': {'Teaching':1},
                              'Paul': {'Teaching':1, 'Cook':2}}

    # Test the function if the job manager is empty
    jm = JobManager()
    category_count = jm.get_category_count_per_name()
    assert category_count == {}


def test_load_from_file():
    csv_content = ('name,category,rate,date,hours'
                   '\nMinh,Teaching,13.58,12/11/2025,4'
                   '\nPaul,Teaching,13.58,12/11/2025,4')
    with open('jobs.csv','w') as file:
        file.write(csv_content)

    # Load the file
    jm = JobManager()
    jm_test = JobManager()
    jm.load_from_file('data.csv')

    # Read from the file to get data to another job manager.
    with open('data.csv','r') as file:
        # Read the header in the csv file first.
        line = file.readline()
        while True:
            line = file.readline()
            if not line:
                break
            name, category, rate, date, hours = line.strip().split(',')
            jm_test.add_job(Job(name,category,float(rate),date,int(hours)))


    # Check if the content is the same for two job managers
    for i in range(len(jm.get_jobs())):
        assert jm.get_jobs()[i] == jm_test.get_jobs()[i]

    # Test invalid file name
    with pytest.raises(FileNotFoundError):
        jm.load_from_file('random_name.csv')


def test_save_from_file():
    j1 = Job('Minh', 'Teaching', 13.58, '12/11/2025', 4)
    j2 = Job('Paul', 'Teaching', 13.58, '12/11/2025', 4)
    jm = JobManager([j1, j2])
    jm.save_to_file('jobs.csv')

    # Create a new test job manager to load from the recently write file
    jm_test = JobManager()
    jm_test.load_from_file('jobs.csv')

    # Test if the content between two job managers is the same.
    assert jm.get_jobs()[0] == jm_test.get_jobs()[0]
    assert jm.get_jobs()[1] == jm_test.get_jobs()[1]

    # Cannot save to a file that is not in csv format
    with pytest.raises(TypeError):
        jm.save_to_file('jobs')




def main():
    test_job_manager_construct()
    test_job_manager_add_job_valid_and_invalid()
    test_job_manager_remove_job_valid_and_invalid()
    test_job_manager_edit_job_valid_and_invalid()
    test_search_by_category()
    test_search_by_rate()
    test_search_by_name_and_date()
    test_total_cost_per_name()
    test_category_count_per_name()
    test_load_from_file()
    test_save_from_file()
if __name__ == '__main__':
    main()
