import csv
import os
import traceback
from datetime import datetime

import custom_module


def read_employees():
    employees_dict = {}
    rows = []
    try:
        with open("../csv/employees.csv", "r") as file:
            reader = csv.reader(file)
            for index, row in enumerate(reader):
                if index == 0:
                    employees_dict["fields"] = row
                else:
                    rows.append(row)
            employees_dict["rows"] = rows
        return employees_dict
    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(
                f"File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}"
            )
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")


employees = read_employees()
import csv
import traceback


def read_employees():
    employees_dict = {}
    rows = []
    try:
        with open("../csv/employees.csv", "r") as file:
            reader = csv.reader(file)
            for index, row in enumerate(reader):
                if index == 0:
                    employees_dict["fields"] = row
                else:
                    rows.append(row)
            employees_dict["rows"] = rows
        return employees_dict
    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(
                f"File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}"
            )
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")


employees = read_employees()


def column_index(column_name):
    return employees["fields"].index(column_name)


employee_id_column = column_index("employee_id")
def first_name(row_number):
    first_name_column = column_index("first_name")
    return employees["rows"][row_number][first_name_column]
def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id
    matches = list(filter(employee_match, employees["rows"]))
    return matches
def employee_find_2(employee_id):
    matches = list(filter(lambda row: int(row[employee_id_column]) == employee_id, employees["rows"]))
    return matches
def sort_by_last_name():
    last_name_column = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_name_column])
    return employees["rows"]
def employee_dict(row):
    result = {}
    fields = employees["fields"]
    for index, field_name in enumerate(fields):
        if field_name == "employee_id":
            continue
        result[field_name] = row[index]
    return result
def all_employees_dict():
    result = {}
    for row in employees["rows"]:
        employee_id = row[employee_id_column]
        result[employee_id] = employee_dict(row)
    return result
def get_this_value():
    return os.getenv("THISVALUE")
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)
set_that_secret("open sesame")
print(custom_module.secret)
def read_csv_file(filename):
    result = {}
    rows = []
    with open(filename, "r") as file:
        reader = csv.reader(file)
        for index, row in enumerate(reader):
            if index == 0:
                result["fields"] = row
            else:
                rows.append(tuple(row))
        result["rows"] = rows
    return result


def read_minutes():
    minutes1_dict = read_csv_file("../csv/minutes1.csv")
    minutes2_dict = read_csv_file("../csv/minutes2.csv")
    return minutes1_dict, minutes2_dict


minutes1, minutes2 = read_minutes()
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    return set1 | set2


minutes_set = create_minutes_set()
def create_minutes_list():
    list_from_set = list(minutes_set)
    converted = list(map(lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")), list_from_set))
    return converted


minutes_list = create_minutes_list()
def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])
    converted = list(map(lambda x: (x[0], x[1].strftime("%B %d, %Y")), minutes_list))
    with open("./minutes.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(minutes1["fields"])
        for row in converted:
            writer.writerow(row)
    return converted
print(employees)