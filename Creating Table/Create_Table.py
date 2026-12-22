from prettytable import PrettyTable

my_Table = PrettyTable(["S.no", "Company_name", "E.Name", "Experience"])

# Adding the rows in table..
my_Table.add_row(["1", "TCS", "Suhana", "2 years"])
my_Table.add_row(["2", "TCS", "Pragati", "3 years"])
my_Table.add_row(["3", "TCS", "Mohit", "4 years"])
my_Table.add_row(["4", "TCS", "Rohit", "5 years"])
print("Table with 4 rows:")
print(my_Table)

# deleting the first row from table...
my_Table.del_row(0)
print("\nAfter deleting the first row:")
print(my_Table)

# Clear all the rows (the column headings stay)....
my_Table.clear_rows()
print("\nAfter clearing all rows:")
print(my_Table)
