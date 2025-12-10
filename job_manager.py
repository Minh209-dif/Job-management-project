"""
job_manager.py

This module defines the Job Manager class, which represents a simple model of
a job management system. This module stores all the job objects and allow
the user to add, remove, edit, search, calculate simple cost and category per worker,
store data in a file for subsequent re-use.
"""

#Import the job object
from job import Job


class JobManager:
    """
    Represents a job management system.

    This system has several functions that the user can use to
    add, remove, edit, search, calculate simple cost and category per worker,
    store data in a file for subsequent re-use.
    """

    def __init__(self, jobs=None):
        """
        Initialise a job management system.

        Parameter:
            jobs: this parameter is optional. If it is not provided, then initialise
            the list of jobs objects to be an empty list, else, include the jobs to the list.
        """

        # Assign empty list first
        self.__jobs = []

        # Assign the jobs from the parameter to the list
        if jobs is not None:
            for job in jobs:
                self.add_job(job)


    def get_jobs(self):
        """
        Return the list of jobs in the job management system.

        Return:
            list: a list of jobs
        """
        return self.__jobs


    def __str__(self):
        """
        Return a string version of all the jobs inside the job management system.

        Return:
            str: each job is listed on each line
        """
        return f'Job Manager: {len(self.__jobs)} jobs'


    def __repr__(self):
        """
        Return a formal string representation of all the jobs inside the job management system.
        This version is intended for debugging and may be used to recreate the object in Python code.

        Return:
            str: a string with all the jobs inside the system
        """
        return f'JobManager({self.__jobs})'


    def add_job(self, job):
        """
        Add a job to the list of the system.

        Parameter:
            job (Job): a job object to add.

        Raise:
            TypeError: if job is not a job object.
            ValueError: if job added results in a worker who have to work for more than 8 hours a day.
        """

        #Type check
        if not isinstance(job, Job):
            raise TypeError(f'Can only add a job')

        #Compute the total hours of working per day
        total_jobs_per_day = self.search_by_name_and_date(job.get_name(), job.get_date())
        total_hours = 0
        for a_job in total_jobs_per_day:
            total_hours += a_job.get_hours()
        total_hours += job.get_hours()

        #Value check
        if total_hours <= 8:
            self.__jobs.append(job)
        else:
            raise ValueError('The total hours exceed 8 hours')


    def remove_job(self, job):
        """
        Remove a job out of the system.

        Parameter:
            job (Job): a job object to remove.

        Raise:
            TypeError: if job is not a job object.
        """

        #Type check
        if not isinstance(job, Job):
            raise TypeError(f'Can only remove a job')

        count = 0
        #Find and remove the job
        for a_job in self.__jobs:
            if a_job == job:
                self.__jobs.remove(a_job)
                count += 1

        if count == 0:
            raise ValueError('Cannot find the job to remove')


    def edit_job(self, old_job, new_job):
        """
        Edit a job in the job management system.

        Parameters:
            old_job (Job): an old job in the job management system.
            new_job (Job): a new job to replace the old job in the job management system.

        Raise:
            TypeError: if any parameter has an invalid input.
            ValueError: if the system cannot find the old job or a new job results in a worker
            who have to work for more than 8 hours a day.
        """

        # Remove the old job from the system
        self.remove_job(old_job)

        # Add the new job to the system and ensure the integrity of the system.
        try:
            self.add_job(new_job)
        except ValueError:
            self.__jobs.append(old_job)
            raise ValueError('The total hours exceed 8 hours')


    def search_by_category(self, category):
        """
        Search for all the jobs with a specific category.

        Parameter:
            category (str): a category of the job.

        Raise:
            TypeError: if the category is not a string.

        Return:
            list: a list of jobs that match the category.
        """

        #Type check
        if not isinstance(category, str):
            raise TypeError(f'Category must be a string')

        return [job for job in self.__jobs if job.get_category() == category]


    def search_by_rate(self, rate):
        """
        Search for all the jobs with a specific rate.

        Parameter:
            rate (float): a rate of the job.

        Raise:
            TypeError: if the rate is not a float.

        Return:
            list: a list of jobs that match the rate.
        """

        #Type check
        if not isinstance(rate, float):
            raise TypeError(f'Rate must be a float')
        if rate < 0:
            raise ValueError(f'Rate must be a positive value')

        return [job for job in self.__jobs if job.get_rate() == rate]


    def search_by_name_and_date(self, name, date):
        """
        Search for all the jobs with a specific name and date.

        Parameter:
            name (str): name of the worker.
            date (str): date of the job.

        Raise:
            TypeError: if any parameter has an invalid input.

        Return:
            list: a list of jobs that match the name and the date.
        """

        # Type check
        if not isinstance(name, str):
            raise TypeError(f'Name must be a string')
        if not isinstance(date, str):
            raise TypeError(f'Date must be a string')

        return [job for job in self.__jobs if (job.get_name() == name) and (job.get_date() == date)]


    def __build_jobs_index(self):
        """
        Turn the job list into a dictionary with the key is the name of the worker and the value is
        a list of all the jobs allocated to that worker.

        Create a new dictionary embedded within the system: jobs_index.

        Return:
            dict: a job index to look for information.
        """
        # Create the job index
        self.__jobs_index = {}
        for job in self.__jobs:
            name = job.get_name()
            if name in self.__jobs_index:
                self.__jobs_index[name].append(job)
            else:
                self.__jobs_index[name] = [job]

        return self.__jobs_index


    def get_total_cost_per_name(self, names):
        """
        Calculate the total cost of the work allocated in the system for each worker given by the user.

        Parameter:
            names (list of str): a list of names that the user wants to calculate the total cost.

        Raise:
            TypeError: if names is not a list of string.

        Return:
            dict: a dictionary that maps each worker found in names to the total cost.
        """
        # Create the job index from the function
        job_index = self.__build_jobs_index()

        # Type check
        if not isinstance(names, list):
            raise TypeError('Names entered must be a list')
        for name in names:
            if not isinstance(name, str):
                raise TypeError('Each name must be a string')

        # Create the dictionary
        total_cost_per_name = {}
        for name in names:
            if name in job_index:
                total_cost_per_name[name] = sum((job.get_rate()*job.get_hours())
                                             for job in job_index[name])

        return total_cost_per_name


    def get_category_count_per_name(self):
        """
        Calculate the total number of jobs per category per worker.

        Return:
            dict: a dictionary that maps name to a dictionary, that maps category to the total number of jobs
            of that category found in the system.
        """
        # Create the job index from the function
        job_index = self.__build_jobs_index()

        # Create the dictionary
        total_category_count_per_name = {}
        for key, value in job_index.items():
            category_dict = {}
            for job in value:
                if job.get_category() in category_dict:
                    category_dict[job.get_category()] += 1
                else:
                    category_dict[job.get_category()] = 1
            total_category_count_per_name[key] = category_dict

        return total_category_count_per_name


    def load_from_file(self, file_name):
        """
        Read a csv file of job details and add them to the job management system.
        """
        try:
            with open(file_name, 'r') as file:
                # Read the header of the csv file first.
                line = file.readline()
                while True:
                    line = file.readline()
                    if not line:
                        break
                    name, category, rate, date, hours = line.strip().split(',')
                    self.add_job(Job(name, category, float(rate), date, int(hours)))
        except FileNotFoundError:
            raise FileNotFoundError('Cannot find the file')


    def save_to_file(self, file_name):
        """
        Write to a csv file all job details found in the job management system.
        """
        if not file_name.endswith('.csv'):
            raise TypeError('This is not a csv file')
        with open(file_name, 'w') as file:
            file.write('name,category,rate,date,hours\n')
            for i in self.__jobs:
                name = i.get_name()
                category = i.get_category()
                rate = i.get_rate()
                date = i.get_date()
                hours = i.get_hours()
                file.write(f'{name},{category},{rate},{date},{hours}\n')