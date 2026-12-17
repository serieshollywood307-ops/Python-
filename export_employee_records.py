
emp=[
["Ram", 35, "male", 50000], ["Amit", 28, "male", 45000],

["Priya", 32, "female", 55000],

["Neha", 26, "female", 40000],

["Rahul", 30, "male", 48000],

["Anjali", 29, "female", 52000],

["Vikas", 38, "male", 65000],

["Pooja", 27, "female", 42000],

["Aman", 34, "male", 58000],

["Sneha", 31, "female", 60000]
]
import csv

with open("emp.csv","w") as f:

    wrt=csv.writer(f)

    wrt.writerows(emp)
