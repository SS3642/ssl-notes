"""Generate a synthetic lab-submission dataset for the Pandas notebook.

One row per (student, lab) submission in a Software Systems Lab style course, plus a
small student table for merging. A few realistic defects are included on purpose:
missing marks (not submitted), a duplicated submission row, and text that needs cleaning.

Run:  python make_lab_data.py   (writes submissions.csv and students.csv next to this file)
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(104)
HERE = Path(__file__).parent

LABS = [(1, "Unix"), (2, "Bash"), (3, "sed-awk"), (4, "Git"), (5, "Make-GDB"),
        (6, "HTML-CSS"), (7, "JavaScript"), (8, "Python")]
DEADLINE = pd.Timestamp("2026-08-07")          # lab 1 deadline; one lab per week
DEPTS = ["CSE", "EE", "ME", "Chem", "Civil"]
FIRST = ["Aarav", "Asha", "Ravi", "Meera", "Kabir", "Isha", "Arjun", "Diya", "Rohan", "Sara",
         "Vivek", "Anaya", "Nikhil", "Tara", "Kunal", "Riya", "Dev", "Neha", "Yash", "Pooja",
         "Om", "Kavya", "Aditya", "Zoya", "Harsh", "Mira", "Varun", "Ira", "Sahil", "Nina"]

students = []
for i, first in enumerate(FIRST):
    dept = DEPTS[i % len(DEPTS)]
    students.append({
        "Roll": f"25B{1000 + i * 7:04d}",
        "Name": first,
        "Dept": dept,
        "Hostel": int(rng.integers(1, 19)),
        "Ability": rng.normal(7.2, 1.3),          # hidden, used only to generate marks
    })
st = pd.DataFrame(students)

rows = []
for _, s in st.iterrows():
    for lab, topic in LABS:
        difficulty = {"sed-awk": 1.2, "Make-GDB": 1.0, "JavaScript": 0.6}.get(topic, 0.0)
        marks = np.clip(s["Ability"] - difficulty + rng.normal(0, 1.0), 0, 10)
        late = int(rng.choice([0, 0, 0, 0, 1, 2, 3]))
        submitted = DEADLINE + pd.Timedelta(weeks=lab - 1, days=late)
        rows.append({
            "Roll": s["Roll"],
            "Lab": lab,
            "Topic": topic,
            "SubmittedOn": submitted.strftime("%d/%m/%Y"),   # day-first text, as exported by a portal
            "Marks": round(float(marks) * 2) / 2,           # half marks
            "LateDays": late,
            "Attempts": int(rng.integers(1, 5)),
        })
sub = pd.DataFrame(rows)

# not submitted: marks and date missing
for idx in rng.choice(len(sub), size=14, replace=False):
    sub.loc[idx, ["Marks", "SubmittedOn"]] = [np.nan, np.nan]
    sub.loc[idx, "LateDays"] = 0
# a duplicated row (the portal exported one submission twice)
sub = pd.concat([sub, sub.iloc[[37]]], ignore_index=True)
# messy text that needs cleaning
sub.loc[sub.index[sub["Topic"] == "Bash"][3], "Topic"] = " bash "
sub.loc[sub.index[sub["Topic"] == "Git"][5], "Topic"] = "GIT"

sub = sub.sample(frac=1.0, random_state=3).reset_index(drop=True)
sub.to_csv(HERE / "submissions.csv", index=False)
st.drop(columns="Ability").to_csv(HERE / "students.csv", index=False)
print(f"wrote submissions.csv ({len(sub)} rows) and students.csv ({len(st)} rows)")
