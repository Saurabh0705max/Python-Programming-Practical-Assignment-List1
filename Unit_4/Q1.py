import csv
import json
import xml.etree.ElementTree as ET

students = [
    [1, "Rahul", "CSE", 85],
    [2, "Aman", "AIML", 90],
    [3, "Neha", "CSE", 78],
    [4, "Riya", "ECE", 65],
    [5, "Ravi", "AIML", 88],
    [6, "Priya", "CSE", 92],
    [7, "Amit", "ECE", 70],
    [8, "Karan", "AIML", 80],
    [9, "Anu", "CSE", 75],
    [10, "Raj", "ECE", 60]
]

with open("students.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow(["ID", "Name", "Branch", "Score"])

    writer.writerows(students)


with open("students.csv", "r") as f:

    reader = csv.DictReader(f)

    data = list(reader)


for student in data:
    student["Score"] = int(student["Score"])
    student["ID"] = int(student["ID"])


print("Average:", sum(s["Score"] for s in data) / len(data))
print("Maximum:", max(s["Score"] for s in data))
print("Minimum:", min(s["Score"] for s in data))

filtered = [s for s in data if s["Score"] >= 70]


with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)


root = ET.Element("Students")

for s in filtered:

    student = ET.SubElement(root, "Student")

    for key, value in s.items():
        ET.SubElement(student, key).text = str(value)

tree = ET.ElementTree(root)

tree.write("students.xml")


html = "<html><body><h2>Student Report</h2><table border='1'>"

for s in filtered:
    html += "<tr>" + "".join(
        f"<td>{v}</td>" for v in s.values()
    ) + "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as f:
    f.write(html)

print("CSV, JSON, XML and HTML created")
