import json
import boto3

table = boto3.resource("dynamodb").Table("visitor-counter")

def lambda_handler(event, context):
    result = table.update_item(
        Key={"id": "resume"},
        UpdateExpression="ADD visits :one",
        ExpressionAttributeValues={":one": 1},
        ReturnValues="UPDATED_NEW",
    )
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"count": int(result["Attributes"]["visits"])}),
    }