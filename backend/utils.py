import csv

def load_workload(file_path):

    workload = []

    with open(file_path, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:
            workload.append(
                int(row["requests"])
            )

    return workload