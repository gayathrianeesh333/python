import csv


data = {
    "Name": ["Anu", "Manu", "Riya"],
    "Age": [20, 21, 22],
    "Course": ["MCA", "BCA", "MBA"]
}


with open("student.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(data.keys())

    for row in zip(*data.values()):
        writer.writerow(row)

print("Dictionary written to CSV file successfully!")


with open("student.csv", "r") as file:
    reader = csv.reader(file)

    print("\nContents of CSV file:")
    for row in reader:
        print(row)
