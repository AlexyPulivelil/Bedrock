import boto3
import json
import os
from botocore.exceptions import ClientError

# For Bedrock API key authentication
api_key = os.getenv('AWS_BEARER_TOKEN_BEDROCK')
if not api_key:
    print("Error: AWS_BEARER_TOKEN_BEDROCK environment variable not set")
    exit(1)

print("Using Bedrock API Key authentication")

# Create client with API key only
client = boto3.client(
    "bedrock-runtime", 
    region_name="ap-south-1",
)

# Add the API key to the client's request signer
def add_api_key_to_request(request, **kwargs):
    request.headers['Authorization'] = f'Bearer {api_key}'

# Register the event handler
client.meta.events.register('before-sign.bedrock-runtime.InvokeModel', add_api_key_to_request)

inference_profile_id = "<add your model's id>"

# Correct payload format for Bedrock
payload = {
    "anthropic_version": "bedrock-2023-05-31",
    "max_tokens": 512,
    "temperature": 0.5,
    "messages": [
        {
            "role": "user",
            "content": "What is the capital of India?"
        }
    ]
}

print(f"Invoking model: {inference_profile_id}")
response = client.invoke_model(
    modelId=inference_profile_id,
    body=json.dumps(payload),
    contentType="application/json"
)

result = json.loads(response["body"].read())
print("Response:")
print(json.dumps(result, indent=2))
