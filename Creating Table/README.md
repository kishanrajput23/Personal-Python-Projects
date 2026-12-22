# Creating Table 🧾

Print neat, aligned tables in the terminal using the **prettytable** module. The script builds a table of employees, then shows how deleting a row and clearing all rows changes it.

## 📌 What you'll learn
- Creating a table with column headings
- Adding, deleting and clearing rows

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `prettytable`)

## 📌 How to run
```bash
cd "Creating Table"
pip install -r requirements.txt
python Create_Table.py
```

## 📌 Example
```
Table with 4 rows:
+------+--------------+---------+------------+
| S.no | Company_name |  E.Name | Experience |
+------+--------------+---------+------------+
|  1   |     TCS      |  Suhana |  2 years   |
|  2   |     TCS      | Pragati |  3 years   |
|  3   |     TCS      |  Mohit  |  4 years   |
|  4   |     TCS      |  Rohit  |  5 years   |
+------+--------------+---------+------------+

After deleting the first row:
+------+--------------+---------+------------+
| S.no | Company_name |  E.Name | Experience |
+------+--------------+---------+------------+
|  2   |     TCS      | Pragati |  3 years   |
|  3   |     TCS      |  Mohit  |  4 years   |
|  4   |     TCS      |  Rohit  |  5 years   |
+------+--------------+---------+------------+

After clearing all rows:
+------+--------------+--------+------------+
| S.no | Company_name | E.Name | Experience |
+------+--------------+--------+------------+
+------+--------------+--------+------------+
```

## 📌 How it works
| Method | What it does |
|---|---|
| `PrettyTable([...])` | creates a table with the given column headings |
| `add_row([...])` | adds a row (one value per column) |
| `del_row(0)` | deletes the row at index 0 (the first row) |
| `clear_rows()` | removes all rows but keeps the headings |

## 📌 Ideas to extend
- Sort the table by a column: `print(my_Table.get_string(sortby="Experience"))`
- Load the rows from a CSV file
