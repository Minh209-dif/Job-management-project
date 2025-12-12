CSC1034: Project 2 
====================

This package is built as a part of the CSC1034: Portfolio-1.

---
# Use of the project

## Purpose
This project is written in Python to develop classes to illustrate a simple job application system.
This project aims for good design and good practice. Therefore, an end-user application is not developed.


## Initialise
1. To use this project, the user has to clone the project from the online repository on GitHub or
download all the given files.


2. This project is created with Python version 3.13.9. Therefore, the user must have the correct 
Python version before running. To check the version, type `python` in the terminal.


3. There are two main files, which are job.py and job_manager.py. These files are the job object 
and job manager object containing the methods (description in details below) to simulate a 
simple job application system. To run these files, the user does not need any dependencies.


## Functions of this project

This project created two classes: job object and job manager object.


1. **The job object simulates real world job:** 


| **Function**                | **Description**                                                                                                                                                                                                                                                                              |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Job()`                     | To generate a job object. This object stores a name of the worker, the category of the job, the rate, the date, and the hour.<br/>- name (str)<br/>- category (str)<br/>- rate (float): need to be positive<br/>- date (str)<br/>- hours (int): need to be positive and no more than 6 hours |
| `get_name()`                | To return the name of the job.                                                                                                                                                                                                                                                               |
| `get_category()`            | To return the category of the job.                                                                                                                                                                                                                                                           |
| `get_rate()`                | To return the rate of the job.                                                                                                                                                                                                                                                               |
| `get_date()`                | To return the date of the job.                                                                                                                                                                                                                                                               |
| `get_hours()`               | To return the hours of the job.                                                                                                                                                                                                                                                              |
| `__str__()`                 | To return the string representation of the job.                                                                                                                                                                                                                                              |
| `__repr__()`                | To return the representation or the construction of the job.                                                                                                                                                                                                                                 |
| `__eq__()`                  | To ensure two jobs with the same attributes are equal.                                                                                                                                                                                                                                       |
| `__hash__()`                | To rewrite the hash function so that the equality check is correct.                                                                                                                                                                                                                          | 


2. **The job manager object simulates a job management system. It has several functions:**


| **Function**                          | **Description**                                                                                                                                                                                                                                                 |
|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `JobManager()`                        | To generate a job manager object. This object stores a list of all job objects.                                                                                                                                                                                 |
| `__str__()`                           | To return the total number of jobs inside the system.                                                                                                                                                                                                           |
| `__repr__()`                          | To return the representation or the construction of the system.                                                                                                                                                                                                 |
| `add_job(job)`                        | To add a job to the system. The system ensure the parameter is a job object and the worker cannot work more than 8 hours a day.                                                                                                                                 |
| `remove_job(job)`                     | To remove a job from the system. The system ensure the parameter is a job object and the user cannot delete a non-existent job.                                                                                                                                 |
| `edit_job(old_job, new_job)`          | To edit a job in the system. The system ensure the user cannot edit a non-existent job or edit a worker working more than 8 hours<br/>a day. The parameters must be job objects.                                                                                |
| `search_by_category(category)`        | To find a job in the system with a specific category. The category must be a string. The system will return a list of all matched jobs. <br/>However, if there is not any matched job, it will return an empty list.                                            |
| `search_by_rate(rate)`                | To find a job in the system with a specific rate. The rate must be a float. The system will return a list of all matched jobs. <br/>However, if there is not any matched job, it will return an empty list.                                                     |
| `search_by_name_and_date(name, date)` | To find a job in the system with a specific name and date. The parameters must be string. The system will return a list of all<br/>matched jobs. However, if there is not any matched job, it will return an empty list.                                        |
| `get_total_cost_per_name(names)`      | To return a dictionary that maps each worker found in names (list of string) to the total cost (float) of the work allocated <br/>in the system for that worker. If there is no worker found in names, it will return an empty dictionary.                      |
| `get_category_count_per_name()`       | To return a dictionary that maps name (string) in the system to a dictionary, that maps category (string) to the total number of jobs (int)<br/> of that category found in the system. If there is no worker in the system, it will return an empty dictionary. |
| `load_from_file(file_name)`           | To read from a csv file of job details and add them to the system. If the programme cannot find the file, it raise an error.                                                                                                                                    |
| `save_from_file(file_name)`           | To write to a csv file all job details found in the system. The file name must have the format '.csv'. Otherwise, the system raise an error.                                                                                                                    |


## Testing
This project comes with 2 test files and 2 data files. The test_job_object.py and test_job_manager.py are the two test 
files for each object to ensure that they function as intended. The instructions to run these test files are below:

1. These files are built on a dependency called pytest. The name of this dependency is included in the requirements.txt.
The user can download this by using `pip` function of Python in the terminal: `pip install -r requirements.txt`


2. The data.csv and jobs.csv are test data for the test file to run. data.csv is for reading from file and jobs.csv is 
for saving to file (jobs.csv has several data inside, but it will not affect the test since the write function will overwrite
every data.)


3. To run the test files, the user uses the terminal: `pytest test_job_object.py -v` or 
`pytest test_job_manager.py -v` depending on the file.


## Reference

## AI:

1. I used ChatGPT to improve my method by creating a job index dictionary:
`def __build_jobs_index(self):`

* By creating an index with the key being the name of the worker, I can find the name of the worker much faster. Thus,
this improves my time complexity in the get_total_cost_per_name().

2. I used ChatGPT to understand how to read from and write to a file. 
* It helps me read from a file and ignore the heading by read the first line outside the loop: `line = file.readline()`


* It helps me with a method called sequence unpacking: `name, category, rate, date, hours = line.strip().split(',')`


* It helps me to check whether a file name is in csv format or not: `if not file_name.endswith('.csv'):`


### Acknowledgement
* I acknowledge the use of [ChatGPT](https://chat.openai.com/) to provide me with the information about the code and 
suggest the function to implement my idea.

### Reference
OpenAI ChatGPT (2025) ChatGPT in response to Nhat Minh Ngo 10 November. Available at: https://chat.openai.com/