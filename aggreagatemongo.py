from pymongo import MongoClient

# Step 1: Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["company"]
collection = db["employees"]

# Step 2: Clean slate and insert sample data
collection.delete_many({})
sample_data = [
    {"name": "Alice", "department": "HR", "salary": 40000},
    {"name": "Bob", "department": "Engineering", "salary": 70000},
    {"name": "Charlie", "department": "Engineering", "salary": 80000},
    {"name": "David", "department": "HR", "salary": 42000},
    {"name": "Eve", "department": "Finance", "salary": 50000},
    {"name": "Frank", "department": "Engineering", "salary": 75000},
]
collection.insert_many(sample_data)

# Step 3: Aggregation Examples

# 1. Group by department and calculate total salary
pipeline1 = [
    {"$group": {"_id": "$department", "total_salary": {"$sum": "$salary"}}}
]

# 2. Group by department and calculate average salary
pipeline2 = [
    {"$group": {"_id": "$department", "avg_salary": {"$avg": "$salary"}}}
]

# 3. Count number of employees in each department
pipeline3 = [
    {"$group": {"_id": "$department", "employee_count": {"$sum": 1}}}
]

# 4. Get max salary in each department
pipeline4 = [
    {"$group": {"_id": "$department", "max_salary": {"$max": "$salary"}}}
]

# 5. Filter employees with salary > 60000, then sort by salary
pipeline5 = [
    {"$match": {"salary": {"$gt": 60000}}},
    {"$sort": {"salary": -1}}
]

# Step 4: Run and print results

def print_results(pipeline, description):
    print(f"\n--- {description} ---")
    for doc in collection.aggregate(pipeline):
        print(doc)

print_results(pipeline1, "Total Salary by Department")
print_results(pipeline2, "Average Salary by Department")
print_results(pipeline3, "Employee Count by Department")
print_results(pipeline4, "Max Salary by Department")
print_results(pipeline5, "Employees with Salary > 60000 (Sorted)")
