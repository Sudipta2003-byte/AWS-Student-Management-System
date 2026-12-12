# AWS Monitoring and Cost Control Configuration

## 1. Amazon CloudWatch

Purpose:
Monitor the health and performance of the EC2 Student Management Server.

## 2. CPU Utilization Alarm

Alarm Name: Student-EC2-High-CPU

Metric: CPUUtilization

Threshold: Greater than 70%

Evaluation Period: 5 minutes

Purpose: Detect unusually high CPU usage.

## 3. EC2 Status Check Alarm

Alarm Name: Student-EC2-Status-Check

Metric: StatusCheckFailed

Threshold: Greater than or equal to 1

Purpose: Detect EC2 instance status-check failures.

## 4. Amazon SNS

Topic Name: Student-Management-Alerts

Purpose:
Send email notifications when CloudWatch alarms are triggered.

Implementation:
- Create an SNS topic.
- Subscribe an authorised email address.
- Confirm the subscription email.
- Connect CloudWatch alarms to the SNS topic.

## 5. CloudWatch Logs

Optional:
- Collect selected application logs.
- Monitor application errors.
- Review logs during testing.

## 6. AWS Budget

Budget Name: Student-Management-Monthly-Budget

Purpose:
Monitor estimated AWS spending and receive budget notifications.

Configure an appropriate spending threshold with an eligible adult.

## 7. Cost Control Measures

- Check Free Tier eligibility and current pricing.
- Monitor usage regularly.
- Avoid NAT Gateway, Load Balancer, RDS and Auto Scaling.
- Stop or delete unused demonstration resources.
- Review storage and snapshot usage.
- Apply project resource tags.

## 8. Evidence to Capture

- CloudWatch CPU alarm screenshot.
- EC2 status-check alarm screenshot.
- SNS subscription confirmation.
- AWS Budget configuration screenshot.
- CloudWatch monitoring screenshot.

## 9. Implementation Status

Monitoring and cost-control design documented. Actual configuration and testing will be completed during the AWS implementation phase.
