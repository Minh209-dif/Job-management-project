"""
job.py

This  module defines the Job class, which represents a simple model of a job used in
the Job Manager System. Each Job object stores information about a job, including
the name of the worker, the category, the rate, the date and the hour allocated to the worker.
"""

class Job:
    """
    Job class represents a job in the Job Manager System.

    Each job has the following attributes: name of the worker, category, rate,
    date, hour allocated.
    Validation is performed to ensure correct types and value for each attribute.
    """


    def __init__(self, name, category, rate, date, hours):
        """
        Initialise a Job object.

        Parameters:
            name (string): name of the worker
            category (string): category of the job
            rate (float): rate of the job
            date (string): date of the job
            hours (float): hours allocated to the worker

        Raises:
            TypeError: if any parameter has an invalid type.
            ValueError: if the rate and hour is not positive and the hour is more than 6.
        """

        # Type checks
        if not isinstance(name, str):
            raise TypeError('Name must be a string.')
        if not isinstance(category, str):
            raise TypeError('Category must be a string.')
        if not isinstance(rate, float):
            raise TypeError('Rate must be a float.')
        if not isinstance(date, str):
            raise TypeError('Date must be a string.')
        if not isinstance(hours, int):
            raise TypeError('Hours must be a int.')

        # Value checks
        if rate < 0:
            raise ValueError('Rate must be a positive value.')
        if hours < 0:
            raise ValueError('Hours must be a positive value.')
        if hours > 6:
            raise ValueError('Each job has less than 6 hours of work.')

        # Assign attributes
        self.__name = name
        self.__category = category
        self.__rate = rate
        self.__date = date
        self.__hours = hours



    def get_name(self):
        """
        Returns the name of the worker having this job.

        Return:
            str: name of the worker.
        """
        return self.__name



    def get_category(self):
        """
        Returns the category of the job.

        Return:
             str: job's category.
        """
        return self.__category



    def get_rate(self):
        """
        Returns the rate of the job.

        Return:
             float: job's rate.
        """
        return self.__rate



    def get_date(self):
        """
        Returns the date of the job.

        Return:
             str: job's date.
        """
        return self.__date



    def get_hours(self):
        """
        Returns the hours allocated to the worker.

        Return:
             float: job's hours.
        """
        return self.__hours



    def __eq__(self, other):
        """
        Comparison between two Job objects.

        Jobs are considered equal if they have the same name, category,
        rate, date and hours.

        Parameter:
            other (Job): another job object to compare to.

        Raise:
            TypeError: if other is not a Job object.

        Return:
             bool: True if both jobs are equal. False otherwise.
        """

        # Type checks
        if not isinstance(other, Job):
            raise TypeError('Both must be an instance of Job.')

        return (self.__name == other.get_name()
                and self.__category == other.get_category()
                and self.__rate == other.get_rate()
                and self.__date == other.get_date()
                and self.__hours == other.get_hours())



    def __hash__(self):
        """
        Returns a hash value for the Job object.

        The hash is based on the name, category, rate, date and hours to
        ensure consistency with equality checks.

        Return:
            int: hash value for the Job object.
        """
        return hash((self.__name, self.__category, self.__rate,
                     self.__date, self.__hours))



    def __str__(self):
        """
        Returns a string representation of the job.

        Return:
             str: Job(comma-separated values of all job details).
        """
        return (f'Job("{self.get_name()}", "{self.get_category()}",'
                f' "{self.get_rate()}", "{self.get_date()}", "{self.get_hours()}")')



    def __repr__(self):
        """
        Returns a formal string representation of the job.

        This version is intended for debugging and may be used to recreate the object
        in Python code.

        Return:
            str: a string with attribute values of the job.
        """
        return (f'Job("{self.get_name()}", "{self.get_category()}",'
                f' "{self.get_rate()}", "{self.get_date()}", "{self.get_hours()}")')
