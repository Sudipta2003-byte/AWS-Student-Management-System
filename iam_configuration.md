# AWS IAM Security Configuration

## 1. Introduction
AWS Identity and Access Management (IAM) controls access to AWS resources securely.

## 2. IAM Users
Create individual IAM identities for authorised administrators and developers when required.

## 3. IAM Groups

### InternDevelopers
Purpose:
- Work with application development.
- Access only the resources required for development.

### CloudOperators
Purpose:
- Monitor infrastructure.
- Review EC2 and CloudWatch information.
- Perform authorised operational tasks.

## 4. IAM Policies

Use least-privilege policies.

Permissions should allow only the specific actions required for each project task.

Avoid granting unnecessary administrator permissions.

## 5. EC2 IAM Role

Role Name: Student-Management-EC2-Role

Purpose:
Allow the EC2 application server to access its designated S3 bucket securely.

Required permissions:
- List the designated bucket.
- Read permitted project files.
- Upload permitted archived logs.

## 6. Security Best Practices

- Enable MFA for privileged accounts.
- Do not use the root account for everyday work.
- Never share passwords or access keys.
- Avoid hardcoding AWS credentials.
- Review permissions regularly.
- Use IAM roles instead of permanent access keys on EC2.

## 7. Access Testing

Test that:
- Permitted S3 operations succeed.
- Unauthorised S3 operations are denied.
- IAM users have only their assigned permissions.

## 8. Implementation Status

IAM security design documented. Actual configuration and permission testing will be completed during the AWS implementation phase.
