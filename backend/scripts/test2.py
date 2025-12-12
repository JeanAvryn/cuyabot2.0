import pandas as pd

xl = pd.ExcelFile("backend/data/barangays.xlsx")
print(xl.sheet_names)
