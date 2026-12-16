import csv
import html
from decimal import Decimal, InvalidOperation
from pathlib import Path


ROOT = Path(__file__).parent


def main():
    with (ROOT / "marks.csv").open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["name", "marks"]:
            raise ValueError("marks.csv must have the headers: name,marks")

        students = []
        for row_number, row in enumerate(reader, start=2):
            name = (row["name"] or "").strip()
            if not name:
                raise ValueError(f"Missing student name on row {row_number}")
            try:
                marks = Decimal((row["marks"] or "").strip())
            except InvalidOperation as error:
                raise ValueError(f"Invalid marks on row {row_number}") from error
            if not marks.is_finite():
                raise ValueError(f"Invalid marks on row {row_number}")
            students.append((name, marks))

    if not students:
        raise ValueError("marks.csv must contain at least one student")

    average = sum((marks for _, marks in students), Decimal(0)) / len(students)
    rows = "\n".join(
        f"      <tr><td>{html.escape(name)}</td><td>{marks:g}</td></tr>"
        for name, marks in students
    )
    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Student Marks</title>
</head>
<body>
  <h1>Student Marks</h1>
  <table>
    <thead><tr><th>Student</th><th>Marks</th></tr></thead>
    <tbody>
{rows}
    </tbody>
  </table>
  <p><strong>Class average:</strong> {average:.2f}</p>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
