# AWS VPC Configuration

## 1. Project Name
AWS Cloud-Based Student Management System

## 2. VPC Details

- VPC Name: Student-Management-VPC
- IPv4 CIDR Block: 10.0.0.0/16
- Tenancy: Default
- Purpose: Isolate and manage AWS project resources.

## 3. Public Subnet

- Subnet Name: Student-Public-Subnet
- IPv4 CIDR Block: 10.0.1.0/24
- Availability Zone: One selected AWS Availability Zone
- Auto-assign Public IPv4: Enabled

## 4. Internet Gateway

- Name: Student-Internet-Gateway
- Attach to: Student-Management-VPC
- Purpose: Provide internet connectivity for the public subnet.

## 5. Route Table

- Name: Student-Public-Route-Table
- Destination: 0.0.0.0/0
- Target: Internet Gateway
- Associate with: Student-Public-Subnet

## 6. EC2 Instance Plan

- Instance Name: Student-Management-Server
- Operating System: Ubuntu or Amazon Linux
- Instance Type: Free Tier eligible micro instance, if available
- Storage: Small EBS volume
- Security: Restricted inbound access

## 7. S3 Storage Plan

- Bucket Name: Unique globally available bucket name
- Access: Private
- Purpose: Store static assets, sample datasets and archived logs.

## 8. Security Plan

- Use IAM roles for EC2 access to S3.
- Apply least-privilege permissions.
- Do not store AWS access keys in application code.
- Restrict SSH access.
- Keep the S3 bucket private.

## 9. Cost Control

- Check Free Tier eligibility and current pricing.
- Configure AWS Budget alerts.
- Avoid NAT Gateway, Load Balancer, RDS and Auto Scaling.
- Delete unused resources after the demonstration.

## 10. Implementation Status

Planning completed. AWS resources will be configured in the implementation phase.
