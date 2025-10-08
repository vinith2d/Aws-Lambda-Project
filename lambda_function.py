import json
import urllib.parse
import boto3

# Initialize DynamoDB client
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('aws_contact_table')

def lambda_handler(event, context):
    try:
        http_method = event.get('httpMethod', '')
        if http_method == 'GET':
            return serve_html('contactus.html')

        elif http_method == 'POST':
            return handle_form_submission(event.get('body', ''))

        else:
            return {
                'statusCode': 405,
                'body': json.dumps({'error': 'Method Not Allowed'})
            }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }

def serve_html(filename):
    """Reads and returns an HTML file"""
    try:
        with open(filename, 'r') as htmlFile:
            htmlContent = htmlFile.read()
        return {
            'statusCode': 200,
            'headers': {"Content-Type": "text/html"},
            'body': htmlContent
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }

def handle_form_submission(form_body):
    """Parses the form data and inserts it into DynamoDB"""
    parsed = urllib.parse.parse_qs(form_body)

    # ✅ Extracting form fields safely
    fname = parsed.get('fname', [''])[0]
    lname = parsed.get('lname', [''])[0]
    email = parsed.get('email', [''])[0]
    message = parsed.get('message', [''])[0]

    # ✅ Insert into DynamoDB
    table.put_item(
        Item={
            'email': email,
            'first_name': fname,
            'last_name': lname,
            'message': message
        }
    )

    # ✅ Return the thank-you page
    return serve_html('success.html')
