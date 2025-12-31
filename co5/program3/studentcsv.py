import csv

filename = "students.csv"
with open(filename, 'r') as file:
    csv_reader = csv.reader(file)

    print("List of students:")
    for row in csv_reader:
        print(row)