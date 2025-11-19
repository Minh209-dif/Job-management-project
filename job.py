class Job:

    def __init__(self, name, category, rate, date, hours):
        if not isinstance(name, str):
            raise TypeError('Name must be a string.')
        if not isinstance(category, str):
            raise TypeError('Category must be a string.')
        if not isinstance(rate, float):
            raise TypeError('Rate must be a float.')
        if rate < 0:
            raise ValueError('Rate must be a positive value.')
        if not isinstance(date, str):
            raise TypeError('Date must be a string.')
        if not isinstance(hours, int):
            raise TypeError('Hours must be a int.')
        if hours > 6:
            raise ValueError('Each job has less than 6 hours of work.')

        self.__name = name
        self.__category = category
        self.__rate = rate
        self.__date = date
        self.__hours = hours

    def get_name(self):
        return self.__name

    def get_category(self):
        return self.__category

    def get_rate(self):
        return self.__rate

    def get_date(self):
        return self.__date

    def get_hours(self):
        return self.__hours

    def __eq__(self, other):
        if not isinstance(other, Job):
            raise TypeError('Both must be an instance of Job.')

        return (self.__category == other.get_category()
                and self.__rate == other.get_rate()
                and self.__hours == other.get_hours())

    def __hash__(self):
        return hash((self.__category, self.__rate, self.__hours))

    def __str__(self):
        return (f'Job("{self.get_name()}", "{self.get_category()}",'
                f' {self.get_rate()}, "{self.get_date()}", {self.get_hours()})')

    def __repr__(self):
        return (f'Job({self.get_name()}, {self.get_category()}, '
                f'{self.get_rate()}, {self.get_date()}, {self.get_hours()})')
