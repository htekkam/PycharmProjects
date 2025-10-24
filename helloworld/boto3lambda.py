import json
import boto3
import os

# Initialize S3 client
s3_client = boto3.client('s3')

def lambda_handler(event, context):
    """
    Lambda handler triggered when a file is uploaded to S3
    """
    print("Received event:", json.dumps(event, indent=2))

    # Get bucket name and file key from event
    bucket_name = event['Records'][0]['s3']['bucket']['name']
    object_key = event['Records'][0]['s3']['object']['key']

    print(f"Bucket: {bucket_name}, Key: {object_key}")

    try:
        # Example: Read file content
        response = s3_client.get_object(Bucket=bucket_name, Key=object_key)
        file_content = response['Body'].read().decode('utf-8')
        print("File content:")
        print(file_content)

        # Example: Create a copy or processed version
        processed_key = f"processed/{object_key}"
        s3_client.put_object(
            Bucket=bucket_name,
            Key=processed_key,
            Body=file_content.upper()  # simple processing
        )

        print(f"Processed file uploaded to: {processed_key}")

        return {
            'statusCode': 200,
            'body': json.dumps('File processed successfully!')
        }

    except Exception as e:
        print("Error processing file:", e)
        return {
            'statusCode': 500,
            'body': json.dumps('Error processing file.')
        }
