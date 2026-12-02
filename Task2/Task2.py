import csv
import json
import os
from dotenv import load_dotenv
import requests

load_dotenv()
api_key = os.getenv("API_KEY")


##Read employees.csv, write employees.json, and save high earners (> 50000)
all_employees = []
high_earners = []


with open("employees.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        emp = {
            "id": int(row["id"]),
            "name": row["name"],
            "department": row["department"],
            "salary": int(row["salary"]),
            "city": row["city"],
        }
        all_employees.append(emp)


        if emp["salary"] > 50000:
            high_earners.append(emp)


with open("employees.json", mode="w", encoding="utf-8") as json_file:
    json.dump(all_employees, json_file, indent=2)


with open("high_earners.csv", mode="w", encoding="utf-8", newline="") as out_csv:
    writer = csv.DictWriter(out_csv, fieldnames=["id", "name", "department", "salary", "city"])
    writer.writeheader()
    writer.writerows(high_earners)


print(f"Rows read: {len(all_employees)} | High earners: {len(high_earners)}")


##Fetch users from API, print first 3, handle errors, and save parsed nested fields
url = "https://jsonplaceholder.typicode.com/users"
headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}


try:
    res = requests.get(url, headers=headers, timeout=5)
    res.raise_for_status()
    users_data = res.json()


    for u in users_data[:3]:
        print(f"{u.get('id')} - {u.get('name')} - {u.get('email')}")


    parsed_users = []
    for u in users_data:
        address = u.get("address") or {}
        company = u.get("company") or {}
        parsed_users.append({
            "id": u.get("id"),
            "name": u.get("name"),
            "email": u.get("email"),
            "city": address.get("city"),
            "company": company.get("name"),
        })


    with open("users.json", mode="w", encoding="utf-8") as users_file:
        json.dump(parsed_users, users_file, indent=2)


except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")
except requests.exceptions.RequestException as err:
    print("Request failed:", err)


##Check /users/9999 for 404
try:
    not_found = requests.get("https://jsonplaceholder.typicode.com/users/9999", headers=headers, timeout=5)
    if not_found.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        print(f"/users/9999 -> {not_found.status_code}")
except requests.exceptions.Timeout:
    print("/users/9999 timed out")
except requests.exceptions.ConnectionError:
    print("/users/9999 connection error")