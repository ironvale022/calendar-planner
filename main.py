from planner.subjects import Subject
from planner.storage import save_subjects,load_subjects


subjects= [
    Subject("ma23c03","Engineering Mathematics",2),
    Subject("ma23c02","Foundational Mathematics",4)
]

save_subjects(subjects,"data/subjects.json")
loaded = load_subjects("data/subjects.json")
print(loaded == subjects)