# EC2 and S3 Configuration Plan

## 1. EC2 Web Server

Instance Name: Student-Management-Server

Purpose: Host the Student Management System.

Operating System: Ubuntu or Amazon Linux

Instance Type: Free Tier eligible micro instance, subject to current AWS eligibility.

Web Application: Python FastAPI

Web Server: Nginx or Apache as a reverse proxy.

Application Port: 8000 (internal application port).

HTTP Port: 80

SSH Port: 22 (restricted to an authorised administrator's IP).

## 2. EC2 Security

- Attach an IAM instance role.
- Do not store AWS access keys on the EC2 instance.
- Allow only required inbound traffic.
- Keep application secrets out of source code.
- Apply security updates.

## 3. S3 Bucket

Bucket Name: Unique globally available name.

Access: Private.

Purpose:
- Store static website assets.
- Store sample access-log datasets.
- Archive application logs.
- Store project backup-related files.

## 4. S3 Folder Structure

```text
student-management-bucket/
├── static-assets/
├── datasets/
└── archived-logs/
```

## 5. IAM Role for EC2

Role Name: Student-Management-EC2-Role

Permissions:
- List the designated S3 bucket.
- Read permitted project files.
- Upload permitted archived logs.

Apply least-privilege permissions.

## 6. Testing Plan

- Verify the Student Portal loads.
- Test student registration.
- Test student record retrieval.
- Verify permitted S3 uploads.
- Verify unauthorised S3 access is denied.

## 7. Backup Plan

- Document EBS snapshot creation.
- Record the snapshot details.
- Document how to restore a volume.
- Keep backup evidence in the project documentation.

## 8. Cost Control

- Use only eligible small resources.
- Check current AWS pricing.
- Configure budget alerts.
- Avoid unnecessary paid services.
- Clean up demonstration resources.

## 9. Implementation Status

Planning completed. EC2 and S3 configuration will be performed during the AWS implementation phase.

