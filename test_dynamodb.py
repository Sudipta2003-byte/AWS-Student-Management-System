
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "backend")
)

import boto3
from moto import mock_aws
import dynamodb


@mock_aws
def test_student_database():
    # Create simulated AWS DynamoDB
    table = dynamodb.create_table()

    # Add student
    dynamodb.add_student(
        table, "S101", "Rahul", "BTech"
    )

    # Search student
    student = dynamodb.search_student(table, "S101")
    print("Search result:", student)

    # Update student
    dynamodb.update_student(
        table, "S101", "Rahul Kumar", "MCA"
    )

    # View students
    print("All students:", dynamodb.view_students(table))

    # Delete student
    dynamodb.delete_student(table, "S101")

    # Verify deletion
    print("After deletion:", dynamodb.search_student(table, "S101"))

    print("\nDynamoDB test completed successfully!")


if __name__ == "__main__":
    test_student_database()
