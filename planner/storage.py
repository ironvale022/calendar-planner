import json
from dataclasses import asdict
from pathlib import Path
from planner.subjects import Subject

def save_subjects(subjects,path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    data = [asdict(i) for i in subjects]
    Path(path).write_text(json.dumps(data,indent=2),encoding="utf-8")

def load_subjects(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return [Subject(**x) for x in data]