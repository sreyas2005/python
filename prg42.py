
import csv

data = {"Name": "Anu", "Age": 21}

# Write data into CSV file
with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    for key, value in data.items():
        writer.writerow([key, value])

# Read and display CSV file
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)