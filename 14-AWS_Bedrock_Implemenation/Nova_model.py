import boto3
import json

prompt_data = """
Act as a Shakespeare and write a poem on machine learning
"""

bedrock = boto3.client(
    service_name='bedrock-runtime',
    region_name='ap-southeast-2',
)

# Amazon Nova uses the 'messages' and 'inferenceConfig' JSON structure
body = json.dumps({
    "messages": [
        {
            "role": "user",
            "content": [{"text": prompt_data.strip()}]
        }
    ],
    "inferenceConfig": {
        "max_new_tokens": 512,
        "temperature": 0.7
    }
})

response = bedrock.invoke_model(
    modelId='amazon.nova-micro-v1:0',
    body=body,
    contentType='application/json',
    accept='application/json'
)

result = json.loads(response['body'].read())

# Extract and print only the generated poem text
poem = result['output']['message']['content'][0]['text']
print(poem)
