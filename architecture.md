
# AWS Cloud-Based Student Management System

## 1. Project Overview

Project Name: AWS Cloud-Based Student Management System

Project Type: Cloud Computing Project

Programming Language: Python

Frontend: HTML, CSS, JavaScript

Backend: FastAPI

Database: SQLite (local development)

Cloud Platform: Amazon Web Services (AWS)

## 2. Project Objectives

- Develop a web-based Student Management System.
- Store and manage student records.
- Design a secure AWS cloud infrastructure.
- Host the application on an EC2 instance.
- Use Amazon S3 for static assets and archived logs.
- Apply IAM roles and policies for access control.
- Monitor infrastructure using CloudWatch.
- Prepare automated backup and recovery procedures.

## 3. Proposed AWS Services

1. Amazon VPC
2. Amazon EC2
3. Amazon S3
4. AWS IAM
5. Amazon CloudWatch
6. Amazon SNS
7. Amazon EBS
8. AWS Budgets

## 4. Application Modules

- Add Student
- View Students
- Update Student
- Delete Student
- Student Database Management
- Access Log Analysis

## 5. Proposed Architecture

User Browser
     |
     v
Student Management Website
     |
     v
Amazon EC2
     |
     v
Python FastAPI Application
     |
     v
Student Database

Additional AWS Services:

- S3: Static assets and archived logs
- IAM: Access management
- CloudWatch: Monitoring
- SNS: Email notifications
- EBS: Backup snapshots
- AWS Budgets: Cost alerts

## 6. Security

- Use restricted IAM permissions.
- Restrict network access.
- Use secure application configuration.
- Monitor system activity.
- Maintain backup procedures.

## 7. Expected Outcome

A cloud-ready Student Management System
with a documented AWS architecture,
monitoring strategy, security design,
and backup and recovery plan.
