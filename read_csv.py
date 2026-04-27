# Reading CSV using split()

with open('courses.csv', mode='r') as csv_file:
    for line in csv_file.readlines():
        c_id, c_name, instructor = line.strip().split(',')
        print(f'{c_id}\t{c_name}\t{instructor}')

with open('country.csv', mode='r') as csv_file:
    for line in csv_file.readlines():
        country, capital, population = line.strip().split(',')
        print(f'{country}\t{capital}\t{population}')

import csv

with open('courses.csv', mode='r') as file:
    csv_reader = csv.reader(file)

    for row in csv_reader:
        c_id = row[0]
        c_name = row[1]
        instructor = row[2]

        print(f'{c_id}\t{c_name}\t{instructor}')

        # --- READING CSV USING split() ---
with open('courses.csv', mode='r') as csv_file:
    for line in csv_file.readlines():
        c_id, c_name, instructor = line.strip().split(',')
        print(f'{c_id}\t{c_name}\t{instructor}')

# --- READING country.csv USING split() ---
with open('country.csv', mode='r') as csv_file:
    for line in csv_file.readlines():
        country, capital, population = line.strip().split(',')
        print(f'{country}\t{capital}\t{population}')

# --- READING CSV USING csv.reader() ---
import csv

print("\n--- USING csv.reader() ---")
with open('courses.csv', mode='r') as file:
    csv_reader = csv.reader(file)

    for row in csv_reader:
        c_id = row[0]
        c_name = row[1]
        instructor = row[2]
        print(f'{c_id}\t{c_name}\t{instructor}')

# --- READING CSV USING csv.DictReader() ---
print("\n--- USING csv.DictReader() ---")
with open('courses.csv', mode='r') as file:
    csv_reader = csv.DictReader(file)

    for row in csv_reader:
        print(f"{row['course_id']}\t{row['course_name']}\t{row['instructor']}")


