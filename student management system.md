# Student Grade Management System

A tool for managing student marks and generating report cards. It comes in two versions: a Python console program and a single-file browser GUI.

## Features

- Add, update and delete student records with marks in five subjects (Math, Science, English, History, Computer)
- Automatic calculation of total marks, percentage, letter grade and GPA
- Class-wide statistics: average, highest and lowest percentage, top scorer, pass rate and grade distribution
- Printable report cards for each student

## Files

| File | Description |
|------|-------------|
| `grade_manager.py` | Console version. Saves data to `students.json` |
| `grade_manager.html` | Browser GUI. Saves data in the browser's local storage |

## Requirements

- **Python version:** Python 3.8 or newer. No extra packages are needed.
- **GUI version:** Any modern web browser. No server or installation is needed.

## Usage

### Python version

```
python grade_manager.py
```

Choose an option from the menu:

1. Add or update a student
2. Delete a student
3. List all students
4. Show class statistics
5. Create a report card (saved as `report_<ID>.txt`)
0. Exit

When updating a student, press Enter at a prompt to keep the current value.

### GUI version

1. Open `grade_manager.html` in a browser.
2. Fill in the form and select **Add student**.
3. Use **Edit** or **Delete** on any row to change a record.
4. Select **Report** to open a report card, then **Print or save as PDF** to export it.
5. Use **Load sample data** to try the app with test students.

## Grading scale

| Percentage | Grade | GPA |
|------------|-------|-----|
| 90 and above | A | 4.0 |
| 80 to 89 | B | 3.0 |
| 70 to 79 | C | 2.0 |
| 60 to 69 | D | 1.0 |
| Below 60 | F | 0.0 |

A student passes with an overall percentage of 40 or more.

## Customizing

- **Subjects:** edit the `SUBJECTS` list in `grade_manager.py` and in the `<script>` section of `grade_manager.html`.
- **Grade cutoffs:** edit the `letter()` function in both files.
- **Pass mark:** change `PASS_MARK` in the Python file and `PASS` in the HTML file.

## Moving data between versions

The two versions do not share data automatically.

- The GUI has **Copy JSON** and **Import JSON** buttons for backing up or moving its data.
- The Python version stores records as an object keyed by student ID, for example `{"S101": {"name": "Asha Raman", "marks": {"Math": 90}}}`. The GUI uses a list of records with an `id` field, so the JSON must be reshaped when moving between them.

## Notes

- Marks must be whole numbers from 0 to 100.
- Data in the GUI is stored per browser. Clearing browser data will remove it, so use **Copy JSON** to keep a backup.
