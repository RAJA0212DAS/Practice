from tkinter import *
from tkinter import ttk
from openpyxl. vworkbook import workbook
from openpyxl import load_workbook

# Create Tkinter Window
win = Tk()
win.title("Adamas University")
win.geometry("900x500")
win.configure(bg="#001F3F")  # Dark navy blue background
wb= load_workbook('time_table.xlsx')


#BACKHAND

ws = wb['SEC C']

column_a =ws['A']

for cell in column_a :
    
    print(cell.value)

print('\n')
row_1 = ws['1']

for cell in row_1:
    print (cell.value)

# Dropdown Menu (Top)
my_combo = ttk.Combobox(win, value=list([cell.value for cell in column_a]), font=("Helvetica", 12))
my_combo.place(x=50, y=10)
my_combo.current(1)

# Dropdown Menu (Top)
my_combo = ttk.Combobox(win, value=list([cell.value for cell in row_1]), font=("Helvetica", 12))
my_combo.place(x=300, y=10)
my_combo.current(1)

