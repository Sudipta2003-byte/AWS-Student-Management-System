
# AWS Cloud-Based Student Management System

## 1. Project Overview
This project develops a cloud-based Student Management System using Python and AWS services.

The application allows users to add, view, update and delete student records.

## 2. Technologies Used
- Python
- FastAPI
- HTML
- CSS
- JavaScript
- SQLite
- Amazon EC2
- Amazon VPC
- Amazon S3
- AWS IAM
- Amazon CloudWatch
- Amazon SNS
- Amazon EBS
- AWS Budgets

## 3. Main Features
- Add student records
- View student records
- Update student details
- Delete student records
- REST API using FastAPI
- Access log analysis
- Cloud infrastructure monitoring
- Backup and recovery planning

## 4. Project Folder Structure

AWS-Student-Management/
- frontend/
- docs/
- dataset/
- scripts/
- screenshots/
- api.py
- database.py
- README.md

## 5. AWS Architecture
The proposed infrastructure uses a custom VPC, public subnet, Internet Gateway and EC2 instance.

S3 provides storage for static assets and archived logs. IAM controls permissions. CloudWatch and SNS support monitoring and notifications. EBS supports backup snapshots.

## 6. Log Analysis
A Python script analyzes sample access logs to identify:
- Total requests
- Successful requests
- 4xx and 5xx errors
- Most visited pages
- Peak traffic hour
- Unique visitor IP addresses

## 7. Project Status
Local FastAPI application: Tested successfully.
AWS infrastructure: Planned, not yet deployed.

