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

    def __jobs_index(self):
        self.__jobs_index = {}
        for i in self.__jobs:
            name = i.get_name()
            if name in self.__jobs_index:
                self.__jobs_index[name].append(i)
            else:
                self.__jobs_index[name] = [i]

    def get_total_cost_per_name(self, names):
        if not isinstance(names, list):
            raise TypeError(f'Names entered must be a list')

        self.__jobs_index()
        total_cost_per_name = {}
        for i in names:
            if i in self.__jobs_index:
                total_cost_per_name[i] = sum(j.get_rate for j in self.__jobs_index[i])
            else:
                total_cost_per_name[i] = 0

        return total_cost_per_name

    def get_category_count_per_name(self):
        self.__jobs_index()
        total_category_count_per_name = {}
        for key, value in self.__jobs_index.items():
            category_dict = {}
            for i in value:
                if i.get_category() in category_dict:
                    category_dict[i.get_category()] += 1
                else:
                    category_dict[i.get_category()] = 1
            total_category_count_per_name[key] = category_dict

        return total_category_count_per_name



    def load_from_file(self, file_name):
        try:
            with open(file_name, 'r') as file:
                for i in file[1:]:
                    name, category, rate, date, hours = i.strip().split(',')
                    self.add_job(Job(name, category, float(rate), date, int(hours)))
        except FileNotFoundError:
            print('Cannot find the file name')


    def save_to_file(self, file_name):
            with open(file_name, 'w') as file:
                file.wrtie('name,category,rate,date,hours\n')
                for i in self.__jobs:
                    file.write(f'{i.get_name},{i.get_category},{i.get_rate},{i.get_date},{i.get_hours}\n')