students = [
    {"name": "Ivan", "grades": [80, 75, 90, 85, 88]},
    {"name": "Olena", "grades": [90, 92, 95, 93, 91]},
]

for s in students:
    avg = sum(s["grades"]) / 5
    print(s["name"], "average:", avg)

for i in range(5):
    avg_subject = sum(s["grades"][i] for s in students) / len(students)
    print(f"Subject {i+1} average:", avg_subject)
