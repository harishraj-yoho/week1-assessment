import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

##Marks, Broadcasting & Weighted Score
marks = np.array([
    [78, 85, 80],
    [65, 70, 72],
    [90, 88, 94],
    [55, 60, 58],
])
print("Marks shape:", marks.shape)
print("Student averages (axis=1):", marks.mean(axis=1))
print("Subject averages (axis=0):", marks.mean(axis=0))

graced_marks = marks + 5
weights = np.array([0.3, 0.3, 0.4])  # weights must sum to 1.0 (3 columns -> 3 weights)
weighted_scores = np.dot(graced_marks, weights)
print("Marks after +5 grace:\n", graced_marks)
print("Weighted scores:", weighted_scores)

##Create & Load employees.csv + Basics

emp_csv_content = """id,name,department,salary,city
1,Arun,Sales,30000,Chennai
2,Priya,HR,45000,Chennai
3,Rahul,IT,60000,Bangalore
4,Divya,IT,75000,Chennai
5,Karthik,Finance,90000,Mumbai
6,Meena,Sales,52000,Bangalore
7,Suresh,IT,68000,Chennai
8,Anitha,HR,48000,Mumbai
"""

with open("employees.csv", "w", encoding="utf-8") as f:
  f.write(emp_csv_content.strip())

df = pd.read_csv("employees.csv")

print("\n--- info() ---")
df.info()
print("\n--- describe() ---")
print(df.describe(include="all"))
print("\n--- iloc (first 3 rows, first 4 cols) ---")
print(df.iloc[0:3, 0:4])
print("\n--- loc (rows 1 to 4, selected cols) ---")
print(df.loc[1:4, ["name", "department", "salary"]])

high_earners = df[df["salary"] > 50000]
chennai_emp = df[df["city"] == "Chennai"]
print("\n--- Salary > 50000 ---")
print(high_earners)
print("\n--- Chennai Employees ---")
print(chennai_emp)

##departments.csv + Dirty Data & Cleaning

dept_data = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing"],
    "head": ["Vikram", "Neha", "Sanjay", "Ramesh", "Kavya"],
    "budget": [400000, 250000, 600000, 500000, 200000],
})
dept_data.to_csv("departments.csv", index=False)
depts = pd.read_csv("departments.csv")


messy = df.copy()
messy.loc[1, "salary"] = np.nan
messy.loc[5, "salary"] = np.nan
messy = pd.concat([messy, messy.iloc[[2]]], ignore_index=True)

print("\nMessy row count before cleaning:", len(messy))

cleaned = messy.drop_duplicates().copy()
median_sal = cleaned["salary"].median()
cleaned["salary"] = cleaned["salary"].fillna(median_sal)


cleaned["id"] = cleaned["id"].astype(int)
cleaned["salary"] = cleaned["salary"].astype(int)
cleaned["name"] = cleaned["name"].astype(str)
cleaned["department"] = cleaned["department"].astype(str)
cleaned["city"] = cleaned["city"].astype(str)

print("Cleaned row count:", len(cleaned))
print(cleaned)

##GroupBy & Merges

dept_summary = (
    cleaned.groupby("department")
    .agg(
        headcount=("id", "count"),
        avg_salary=("salary", "mean"),
        max_salary=("salary", "max"),
    )
    .reset_index()
)
print("\n--- Department Summary ---")
print(dept_summary)


inner_merged = pd.merge(cleaned, depts, on="department", how="inner")
left_merged = pd.merge(cleaned, depts, on="department", how="left")
outer_merged = pd.merge(cleaned, depts, on="department", how="outer")

print("\n--- Inner Merge (first 5 rows) ---")
print(inner_merged.head())

print("\n--- Left Merge (first 5 rows) ---")
print(left_merged.head())

print("\n--- Outer Merge ---")
print(outer_merged)

no_emp_depts = outer_merged[outer_merged["id"].isna()]["department"].unique()
print("\nDepartment(s) with no employees:", list(no_emp_depts))

##Four Charts (Saved as PNG)

plt.figure(figsize=(7, 4))
plt.bar(
    dept_summary["department"],
    dept_summary["avg_salary"],
    color="steelblue",
    label="Avg Salary",
)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("chart_bar_avg_salary.png")
plt.close()
print("Insight 1 (Bar): Finance has the highest average salary among active departments.")


plt.figure(figsize=(7, 4))
plt.hist(
    cleaned["salary"], bins=5, color="teal", edgecolor="black", label="Salaries"
)
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("chart_hist_salary.png")
plt.close()
print("Insight 2 (Histogram): Most employees earn between 45,000 and 75,000.")


plt.figure(figsize=(7, 4))
plt.scatter(
    cleaned["id"], cleaned["salary"], color="darkorange", label="Employee Salary"
)
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("chart_scatter_id_salary.png")
plt.close()
print("Insight 3 (Scatter): Salaries are spread across IDs with no strict upward trend by ID.")



plt.figure(figsize=(7, 4))
plt.plot(
    depts["department"],
    depts["budget"],
    marker="o",
    color="purple",
    label="Department Budget",
)
plt.title("Budget Across Departments")
plt.xlabel("Department")
plt.ylabel("Budget")
plt.legend()
plt.tight_layout()
plt.savefig("chart_line_budget.png")
plt.close()
print("Insight 4 (Line): IT has the largest planned budget, while Marketing has the smallest.")