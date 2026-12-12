
import boto3
import json
import os

TABLE_NAME = os.environ.get("TABLE_NAME", "StudentRecords")


def get_table():
    dynamodb = boto3.resource(
        "dynamodb",
        region_name=os.environ.get("AWS_REGION", "us-east-1")
    )
    return dynamodb.Table(TABLE_NAME)


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "GET,POST,PUT,DELETE,OPTIONS"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):

    method = (
        event.get("requestContext", {})
        .get("http", {})
        .get("method")
        or event.get("httpMethod", "")
    )

    path = event.get("rawPath") or event.get("path", "/")
    path = path.rstrip("/") or "/"

    if method == "OPTIONS":
        return response(200, {"message": "OK"})

    try:
        table = get_table()

        # ADD AND VIEW STUDENTS
        if path == "/students":

            if method == "POST":
                data = json.loads(event.get("body") or "{}")

                required = ["student_id", "name", "course"]

                if not all(data.get(field) for field in required):
                    return response(400, {
                        "message": "Student ID, name and course are required"
                    })

                table.put_item(Item={
                    "student_id": data["student_id"],
                    "name": data["name"],
                    "course": data["course"]
                })

                return response(201, {
                    "message": "Student added successfully"
                })

            elif method == "GET":
                result = table.scan()

                return response(200, {
                    "students": result.get("Items", [])
                })

        # SEARCH, UPDATE AND DELETE
        elif path.startswith("/students/"):

            student_id = path.split("/")[-1]

            if not student_id:
                return response(400, {"message": "Student ID required"})

            if method == "GET":
                result = table.get_item(
                    Key={"student_id": student_id}
                )

                student = result.get("Item")

                if not student:
                    return response(404, {"message": "Student not found"})

                return response(200, student)

            elif method == "PUT":
                data = json.loads(event.get("body") or "{}")

                if not data.get("name") or not data.get("course"):
                    return response(400, {
                        "message": "Name and course are required"
                    })

                existing = table.get_item(
                    Key={"student_id": student_id}
                ).get("Item")

                if not existing:
                    return response(404, {"message": "Student not found"})

                table.update_item(
                    Key={"student_id": student_id},
                    UpdateExpression="SET #n = :name, course = :course",
                    ExpressionAttributeNames={"#n": "name"},
                    ExpressionAttributeValues={
                        ":name": data["name"],
                        ":course": data["course"]
                    }
                )

                return response(200, {
                    "message": "Student updated successfully"
                })

            elif method == "DELETE":
                existing = table.get_item(
                    Key={"student_id": student_id}
                ).get("Item")

                if not existing:
                    return response(404, {"message": "Student not found"})

                table.delete_item(
                    Key={"student_id": student_id}
                )

                return response(200, {
                    "message": "Student deleted successfully"
                })

        if path != "/students" and not path.startswith("/students/"):
            return response(404, {"message": "Route not found"})

        return response(405, {"message": "Method not allowed"})

    except json.JSONDecodeError:
        return response(400, {"message": "Invalid JSON body"})

    except Exception as error:
        print("Lambda error:", str(error))
        return response(500, {"message": "Internal server error"})
