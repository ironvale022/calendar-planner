# Year Study and Daily Planner

A planner built for a college student's whole academic year. It helps me plan my studying and my days: revision time spread across the days left before each exam, a daily to-do view, and a calendar. Attendance tracking is one supporting part of it.

I'm a first-year Automobile Engineering student learning computer science by building real tools I'll use myself. This project is built step by step, one version at a time.

> **Status:** early development. Currently working on **v0.1**.

## Planned features

**Core**
- **Study planner:** add subjects, exam dates and holidays. Revision time is spread over the days left before each exam, skips class hours and holidays, and gives more time to harder subjects. Syllabus units can be ticked off as done.
- **Daily planner:** a "today" view with classes, study blocks, tasks and deadlines. Unfinished tasks carry over to the next day.
- **Calendar view:** monthly and yearly views showing classes, holidays, exams, study blocks and deadlines together.

**Supporting**
- **Attendance tracker:** weekly timetable, present/absent marking, percentage per subject, a warning near the minimum (default 75%, configurable).

## Roadmap

- [x] **v0.1:** subjects, timetable and config saved in JSON files
- [ ] **v0.2:** daily planner (today view and tasks)
- [ ] **v0.3:** exam dates, holidays and difficulty-weighted study plan
- [ ] **v0.4:** attendance marking, percentage per subject and warning
- [ ] **v0.5:** bunk calculator, monthly and yearly calendar view
- [ ] **v1.0:** Streamlit interface and `.ics` export for Google Calendar

## Project structure

```
calendar-planner/
  README.md
  main.py
  planner/        # the planner's logic
    subjects.py
    daily.py
    study_plan.py
    attendance.py
    calendar_view.py
  data/           # personal JSON data (kept out of Git), plus example files
  tests/          # automated tests
```

## Your data stays private

Your real subjects, timetable and attendance live in `data/*.json`, which is listed in `.gitignore` and never uploaded. Only placeholder files named `data/example_*.json` are committed, so you can copy them and fill in your own details.

## Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/<your-username>/calendar-planner.git
cd calendar-planner
python main.py
```

The planner is still at an early stage, so there is not much to run yet. This section will be updated as each version lands.

## What I'm learning

Python dataclasses, JSON storage, input validation, testing with pytest, date and time handling, Git workflow and, later, building a small web interface with Streamlit.
