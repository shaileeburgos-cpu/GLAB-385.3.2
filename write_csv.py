import csv

with open('output.csv', 'w', newline='') as file:
    csv_writer = csv.writer(file)

    csv_writer.writerow(['Name', 'Age', 'City'])
    csv_writer.writerow(['John', '25', 'New York'])
    csv_writer.writerow(['Alice', '30', 'San Francisco'])

print("CSV file created successfully!")
