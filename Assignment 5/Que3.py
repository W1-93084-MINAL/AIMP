import pandas as pd

## Create a list of empids and names (10 employees).
empids = [101, 102, 103, 104, 105, 106, 107, 108, 109, 110]
names  = ['Minal', 'Shruti', 'Neha', 'Priya', 'Sonal',
          'Avantika', 'Anjali', 'Rohit', 'Pooja', 'Kunal']

## Convert list into Series.
emp_series = pd.Series(names, index=empids)

## Print type of Series.
print("Type of emp_series:", type(emp_series))

## Convert Series into DataFrame.
emp_df = emp_series.to_frame(name='Employee_Name')
emp_df.index.name = 'EmpID'

## Display all records.
print(emp_df)

## Save the record in csv file (MyRecord.csv).
emp_df.to_csv("MyRecord.csv")
print("Data saved to MyRecord.csv")
