import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Tasks')  # must match the DynamoDB table name you create

def lambda_handler(event, context):
    try:
        result = table.scan()
        items = result.get('Items', [])

        # Sort newest first
        items.sort(key=lambda x: x.get('createdAt', ''), reverse=True)

        return response(200, {'tasks': items})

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