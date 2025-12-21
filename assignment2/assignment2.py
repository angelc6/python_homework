import csv
import traceback

#### TASK 2 ####
def read_employees():
    data = {}
    rows = []

    try:
        with open("../csv/employees.csv", newline="") as f:
            reader = csv.reader(f)
            for i, row in enumerate(reader):
                if i == 0:
                    data["fields"] = row
                else:
                    rows.append(row)
            data["rows"] = rows
            return data
        
    except Exception as e:
        print(type(e).__name__, e)
        raise

employees = read_employees()
print(employees)

#### TASK 3 ####
def column_index(column_name):
    return employees["fields"].index(column_name)

employee_id_column = column_index("employee_id")

#### TASK 4 #####
def first_name(row_number):
    idx = column_index("first_name")
    return employees["rows"][row_number][idx]

#### TASK 5 ####
def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id
    
    return list(filter(employee_match, employees["rows"]))

#### TASK 6 ####
def employee_find_2(employee_id):
    return list(
        filter(lambda row: int(row[employee_id_column]) == employee_id, employees["rows"])
    )

#### TASK 7 ####
def sort_by_last_name():
    last_idx = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_idx])
    return employees["rows"]

sort_by_last_name()
print(employees)

#### TASK 8 ####
def employee_dict(row):
    result = {}
    for i , field in enumerate(employees["fields"]):
        if field != "employee_id":
            result[field] = row[i]
    return result

#### TASK 9####
def all_employees_dict():
    result = {}
    for row in employees["rows"]:
        emp_id = row[employee_id_column]
        result[emp_id] = employee_dict(row)
    return result

### TASK 10 ####
import os
def get_this_value():
    return os.getenv("THISVALUE")

#### TASK 11 ###
import custom_module

def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)

set_that_secret("new secret")
print(custom_module.secret)

#### TASK 12 ####
def read_minutes_file(path):
    data = {"fields": [], "rows": []}
    with open(path, newline="") as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if i == 0:
                data["fields"] = row
            else:
                data["rows"].append(tuple(row))
    return data

def read_minutes():
    m1 = read_minutes_file("../csv/minutes1.csv")
    m2 = read_minutes_file("../csv/minutes2.csv")
    return m1, m2

minutes1, minutes2 = read_minutes()
print(minutes1)
print(minutes2)

#### TASK 13 ###
def create_minutes_set():
    return set(minutes1["rows"]) | set(minutes2["rows"])

minutes_set = create_minutes_set()

##### TASK 14 ####
from datetime import datetime

def create_minutes_list():
    return list(
        map(lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")), minutes_set)
    )
minutes_list = create_minutes_list()
print(minutes_list)


#### TASK 15 ###
def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])

    converted = list(
        map(lambda x: (x[0], x[1].strftime("%B %d, %Y")), minutes_list)
    )

    with open("minutes.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(minutes1["fields"])
        writer.writerows(converted)
    return converted

write_sorted_list()