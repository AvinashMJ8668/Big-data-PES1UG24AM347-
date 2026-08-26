import csv
import random


departments = ['CSE', 'AIML', 'ECE', 'ISE']
subjects = ['AI', 'CN', 'DBMS', 'DS', 'ML', 'OS']
names = ['Aarav', 'Aditi', 'Avinash', 'Bhavya', 'Chetan', 'Divya', 'Harish', 'Kavya', 'Pooja', 'Rahul', 'Sneha', 'Varun']

def generate_csv(filename, total_records):
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        
        writer.writerow(['Student_ID', 'Department', 'Name', 'Subject', 'Marks'])
        
        for i in range(1, total_records + 1):
            student_id = 1000 + i
            dept = random.choice(departments)
            name = random.choice(names)
            subject = random.choice(subjects)
            marks = round(random.uniform(30.0, 99.0), 2)
            
            writer.writerow([student_id, dept, name, subject, marks])

# Generate all 4 benchmark datasets
generate_csv("dataset/dataset_A_1000.csv", 1000)
generate_csv("dataset/dataset_B_10000.csv", 10000)
generate_csv("dataset/dataset_C_100000.csv", 100000)
generate_csv("dataset/dataset_D_1000000.csv", 1000000)