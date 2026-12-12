flowchart TD
    A[User Browser] --> B[Internet Gateway]
    B --> C[Custom AWS VPC]
    C --> D[Public Subnet]
    D --> E[EC2 Linux Instance]
    E --> F[FastAPI Student Portal]
    F --> G[Student Database]

    E --> H[S3 Storage]
    E --> I[CloudWatch Monitoring]
    I --> J[SNS Email Alerts]
    E --> K[EBS Volume]
    K --> L[EBS Snapshots]
    M[IAM Role] --> E
    N[AWS Budgets] --> O[Cost Alerts]