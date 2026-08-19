import json
import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Tasks')  # must match the DynamoDB table name you create

def lambda_handler(event, context):
    try:
        body = json.loads(event['body'])
        task_text = body.get('task', '').strip()

        if not task_text:
            return response(400, {'error': 'Task text is required'})

        item = {
            'taskId': str(uuid.uuid4()),
            'task': task_text,
            'createdAt': datetime.utcnow().isoformat()
        }

        table.put_item(Item=item)

        return response(200, {'message': 'Task added', 'item': item})

    except Exception as e:
        return response(500, {'error': str(e)})


def response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'OPTIONS,POST,GET'
        },
        'body': json.dumps(body)
    }