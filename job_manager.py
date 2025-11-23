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
        pass

    def remove_job(self, job):
        pass

    def edit_job(self, old_job, new_job):
        pass

    def search_by_category(self, category):
        pass

    def search_by_rate(self, rate):
        pass

    def search_by_name_and_date(self, name, date):
        pass

    def get_total_cost_per_name(self, names):
        pass

    def get_category_count_per_name(self):
        pass

    def load_from_file(self, file_name):
        pass

    def save_to_file(self, file_name):
        pass
