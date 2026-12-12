
import boto3
from boto3.dynamodb.conditions import Key

TABLE_NAME = "StudentRecords"


def create_table():
    dynamodb = boto3.resource(
        "dynamodb",
        region_name="us-east-1"
    )

    existing_tables = list(dynamodb.tables.all())

    if TABLE_NAME in [table.name for table in existing_tables]:
        return dynamodb.Table(TABLE_NAME)

    table = dynamodb.create_table(
        TableName=TABLE_NAME,
        KeySchema=[
            {
                "AttributeName": "student_id",
                "KeyType": "HASH"
            }
        ],
        AttributeDefinitions=[
            {
                "AttributeName": "student_id",
                "AttributeType": "S"
            }
        ],
        BillingMode="PAY_PER_REQUEST"
    )

    table.wait_until_exists()
    return table


def add_student(table, student_id, name, course):
    table.put_item(
        Item={
            "student_id": student_id,
            "name": name,
            "course": course
        }
    )
    print("Student added successfully!")


def view_students(table):
    response = table.scan()
    return response.get("Items", [])


def search_student(table, student_id):
    response = table.get_item(
        Key={"student_id": student_id}
    )
    return response.get("Item")


def update_student(table, student_id, name, course):
    table.update_item(
        Key={"student_id": student_id},
        UpdateExpression="SET #n = :name, course = :course",
        ExpressionAttributeNames={"#n": "name"},
        ExpressionAttributeValues={
            ":name": name,
            ":course": course
        }
    )


def delete_student(table, student_id):
    table.delete_item(
        Key={"student_id": student_id}
    )
