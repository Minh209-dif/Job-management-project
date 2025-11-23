from job import Job


class JobManager:

    def __init__(self, jobs=None):
        self.__jobs = []

        if jobs is not None:
            for i in jobs:
                self.add_job(i)

    def get_jobs(self):
        return self.__jobs

    def __str__(self):
        return f'Job Manager: {'\n'.join(str(x) for x in self.__jobs)}'

    def __repr__(self):
        return f'JobManager({' ,'.join(repr(x) for x in self.__jobs)})'

    def add_job(self, job):
        if not isinstance(job, Job):
            raise TypeError(f'Can only add a job')

        total_jobs_per_day = self.search_by_name_and_date(job.get_name(), job.get_date())
        total_hours = 0
        for i in total_jobs_per_day:
            total_hours += i.get_hours()
        total_hours += job.get_hours()

        if total_hours < 8:
            self.__jobs.append(job)
        else:
            raise ValueError('The total hours exceed 8 hours')

    def remove_job(self, job):
        if not isinstance(job, Job):
            raise TypeError(f'Can only remove a job')

        for i in self.__jobs:
            if i == job:
                self.__jobs.remove(i)

    def edit_job(self, old_job, new_job):
        pass

    def search_by_category(self, category):
        if not isinstance(category, str):
            raise TypeError(f'Category must be a string')

        return [i for i in self.__jobs if i.get_category() == category]

    def search_by_rate(self, rate):
        if not isinstance(rate, float):
            raise TypeError(f'Rate must be a float')
        if rate < 0:
            raise ValueError(f'Rate must be a positive value')

        return [i for i in self.__jobs if i.get_rate() == rate]

    def search_by_name_and_date(self, name, date):
        if not isinstance(name, str):
            raise TypeError(f'Name must be a string')
        if not isinstance(date, str):
            raise TypeError(f'Date must be a string')

        return [i for i in self.__jobs if (i.get_name() == name) and (i.get_date() == date)]

    def get_total_cost_per_name(self, names):
        pass

    def get_category_count_per_name(self):
        pass

    def load_from_file(self, file_name):
        pass

    def save_to_file(self, file_name):
        pass
