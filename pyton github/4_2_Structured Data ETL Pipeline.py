
import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 88, "Pass"],
    [2, "Diya", "IT", 76, "Pass"],
    [3, "Kabir", "CSE", 45, "Pass"],
    [4, "Meera", "ECE", 91, "Pass"],
    [5, "Ishaan", "IT", 32, "Fail"],
    [6, "Sara", "ECE", 82, "Pass"],
    [7, "Rohan", "CSE", 67, "Pass"],
    [8, "Anaya", "IT", 94, "Pass"],
    [9, "Dev", "ECE", 58, "Pass"],
    [10, "Tara", "CSE", 73, "Pass"]
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(records)

with open("students.csv", "r") as f:
    data = list(csv.DictReader(f))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [r["Score"] for r in data]

groups = defaultdict(list)

for row in data:
    groups[row["Branch"]].append(row["Score"])

print("Mean:", statistics.mean(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Count:", len(scores))

for branch, values in groups.items():
    print(branch, statistics.mean(values), len(values))

cleaned = [r for r in data if r["Score"] >= 60]

with open("students.json", "w") as f:
    json.dump(cleaned, f, indent=4)

root = ET.Element("Students")

for row in cleaned:
    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)

ET.ElementTree(root).write(
    "students.xml",
    encoding="unicode",
    xml_declaration=True
)

html = [
    "<html><head><title>Student Report</title>",
    "<style>body{font-family:Arial}table{border-collapse:collapse}"
    "td,th{border:1px solid;padding:8px}</style></head><body>",
    "<h1>Student Report</h1><table>",
    "<tr><th>ID</th><th>Name</th><th>Branch</th>"
    "<th>Score</th><th>Status</th></tr>"
]

for row in cleaned:
    html.append(
        "<tr>" + "".join(
            f"<td>{escape(str(row[k]))}</td>" for k in row
        ) + "</tr>"
    )

html.append("</table></body></html>")

with open("students.html", "w") as f:
    f.write("".join(html))

print("CSV, JSON, XML and HTML files created")
