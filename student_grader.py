import json
from pathlib import Path
 
DATA_FILE = Path("students.json")
SUBJECTS = ["Math", "Science", "English", "History", "Computer"]
PASS_MARK = 40
 
 
# ---------- storage (json + with open) ----------
def load():
    if not DATA_FILE.exists():
        return {}
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)
 
 
def save(db):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2)
 
 
# ---------- calculations ----------
def letter(pct):
    for cutoff, grade, gpa in [(90, "A", 4.0), (80, "B", 3.0), (70, "C", 2.0), (60, "D", 1.0)]:
        if pct >= cutoff:
            return grade, gpa
    return "F", 0.0
 
 
def summarize(student):
    marks = student["marks"]
    total = sum(marks.values())
    pct = total / (100 * len(marks)) * 100
    grade, gpa = letter(pct)
    return {"total": total, "pct": pct, "grade": grade, "gpa": gpa}
 
 
def class_stats(db):
    if not db:
        return None
    rows = {sid: summarize(s) for sid, s in db.items()}
    pcts = [r["pct"] for r in rows.values()]
    dist = {}
    for r in rows.values():
        dist[r["grade"]] = dist.get(r["grade"], 0) + 1
    top = max(rows, key=lambda k: rows[k]["pct"])
    return {
        "count": len(pcts),
        "average": sum(pcts) / len(pcts),
        "highest": max(pcts),
        "lowest": min(pcts),
        "topper": db[top]["name"],
        "pass_rate": 100 * sum(p >= PASS_MARK for p in pcts) / len(pcts),
        "distribution": dist,
    }
 
 
# ---------- admin actions ----------
def ask_marks(old=None):
    marks = {}
    for sub in SUBJECTS:
        while True:
            hint = f" [{old[sub]}]" if old else ""
            raw = input(f"  {sub} (0-100){hint}: ").strip()
            if not raw and old:
                marks[sub] = old[sub]
                break
            if raw.isdigit() and 0 <= int(raw) <= 100:
                marks[sub] = int(raw)
                break
            print("  Enter a whole number from 0 to 100.")
    return marks
 
 
def add_or_update(db):
    sid = input("Student ID: ").strip().upper()
    if not sid:
        return
    old = db.get(sid)
    name = input(f"Name{' [' + old['name'] + ']' if old else ''}: ").strip() or (old["name"] if old else sid)
    db[sid] = {"name": name, "marks": ask_marks(old["marks"] if old else None)}
    save(db)
    print("Updated." if old else "Added.")
 
 
def delete(db):
    sid = input("Student ID to delete: ").strip().upper()
    if db.pop(sid, None):
        save(db)
        print("Deleted.")
    else:
        print("No such student.")
 
 
# ---------- output formatting ----------
def show_table(db):
    header = f"{'ID':<8}{'Name':<18}" + "".join(s[:5].rjust(7) for s in SUBJECTS)
    header += "Total".rjust(7) + "%".rjust(8) + "Grade".rjust(7) + "GPA".rjust(6)
    print(header)
    print("-" * len(header))
    for sid, s in sorted(db.items()):
        r = summarize(s)
        cells = "".join(str(s["marks"][sub]).rjust(7) for sub in SUBJECTS)
        print(f"{sid:<8}{s['name']:<18}{cells}{r['total']:>7}{r['pct']:>8.1f}{r['grade']:>7}{r['gpa']:>6.1f}")
 
 
def show_stats(db):
    st = class_stats(db)
    if not st:
        print("No students yet.")
        return
    print(f"Students: {st['count']}")
    print(f"Class average: {st['average']:.2f}%")
    print(f"Highest: {st['highest']:.2f}% ({st['topper']})   Lowest: {st['lowest']:.2f}%")
    print(f"Pass rate: {st['pass_rate']:.0f}%")
    for g in "ABCDF":
        print(f"  {g}: {'#' * st['distribution'].get(g, 0)} {st['distribution'].get(g, 0)}")
 
 
def report_card(db):
    sid = input("Student ID: ").strip().upper()
    if sid not in db:
        print("No such student.")
        return
    s, r = db[sid], summarize(db[sid])
    lines = ["=" * 40, "REPORT CARD".center(40), "=" * 40,
             f"Name: {s['name']}", f"ID:   {sid}", "-" * 40]
    for sub in SUBJECTS:
        m = s["marks"][sub]
        lines.append(f"{sub:<20}{m:>5}/100{letter(m)[0]:>8}")
    lines += ["-" * 40, f"{'Total':<20}{r['total']:>5}/{100 * len(SUBJECTS)}",
              f"{'Percentage':<20}{r['pct']:>7.2f}%",
              f"{'Grade / GPA':<20}{r['grade']:>5} / {r['gpa']:.1f}",
              f"{'Result':<20}{'PASS' if r['pct'] >= PASS_MARK else 'FAIL':>7}"]
    text = "\n".join(lines)
    print(text)
    with open(f"report_{sid}.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"\nSaved to report_{sid}.txt")
 
 
def main():
    db = load()
    menu = {"1": ("Add / update student", add_or_update), "2": ("Delete student", delete),
            "3": ("List students", show_table), "4": ("Class statistics", show_stats),
            "5": ("Report card", report_card)}
    while True:
        print("\n== Student Grade Management ==")
        for k, (label, _) in menu.items():
            print(f"{k}. {label}")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        if choice in menu:
            menu[choice][1](db)
        else:
            print("Invalid choice.")
 
 
if __name__ == "__main__":
    main()
 
