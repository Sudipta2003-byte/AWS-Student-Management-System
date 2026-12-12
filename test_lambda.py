
import os
import sys
import json
import boto3

from pathlib import Path
from moto import mock_aws

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "backend")
)

import lambda_function


@mock_aws
def run_tests():

    # Configure local AWS simulation
    os.environ["AWS_ACCESS_KEY_ID"] = "testing"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
    os.environ["AWS_DEFAULT_REGION"] = "us-east-1"
    os.environ["AWS_REGION"] = "us-east-1"
    os.environ["AWS_EC2_METADATA_DISABLED"] = "true"
    os.environ["TABLE_NAME"] = "StudentRecords"

    # Create simulated DynamoDB table
    dynamodb = boto3.resource(
        "dynamodb",
        region_name="us-east-1"
    )

    dynamodb.create_table(
        TableName="StudentRecords",
        KeySchema=[
            {"AttributeName": "student_id", "KeyType": "HASH"}
        ],
        AttributeDefinitions=[
            {"AttributeName": "student_id", "AttributeType": "S"}
        ],
        BillingMode="PAY_PER_REQUEST"
    )

    def send_request(method, path, body=None):
        event = {
            "requestContext": {
                "http": {"method": method}
            },
            "rawPath": path
        }

        if body is not None:
            event["body"] = json.dumps(body)

        return lambda_function.lambda_handler(event, None)

    # 1. Add student
    result = send_request(
        "POST",
        "/students",
        {
            "student_id": "S101",
            "name": "Rahul",
            "course": "BTech"
        }
    )

    assert result["statusCode"] == 201
    print("1. Add student: SUCCESS")

    # 2. View all students
    result = send_request("GET", "/students")
    assert result["statusCode"] == 200
    print("2. View students:", result["body"])

    # 3. Search student
    result = send_request("GET", "/students/S101")
    assert result["statusCode"] == 200
    print("3. Search student: SUCCESS")

    # 4. Update student
    result = send_request(
        "PUT",
        "/students/S101",
        {
            "name": "Rahul Kumar",
            "course": "MCA"
        }
    )

    assert result["statusCode"] == 200
    print("4. Update student: SUCCESS")

    # 5. Delete student
    result = send_request("DELETE", "/students/S101")
    assert result["statusCode"] == 200
    print("5. Delete student: SUCCESS")

    # 6. Verify deletion
    result = send_request("GET", "/students/S101")
    assert result["statusCode"] == 404
    print("6. Verify deletion: SUCCESS")

    print("\nALL LAMBDA TESTS PASSED!")


if __name__ == "__main__":
    run_tests()