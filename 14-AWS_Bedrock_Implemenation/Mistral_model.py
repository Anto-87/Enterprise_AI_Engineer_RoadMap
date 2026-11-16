import boto3
import json

prompt_data = """
Act as a Shakespeare and write a poem on machine learning
"""

bedrock = boto3.client(
    service_name='bedrock-runtime',
    region_name='ap-southeast-2',
)

# Mistral models require 'prompt' and 'max_tokens' in the request body
body = json.dumps({
    "prompt": f"<s>[INST] {prompt_data.strip()} [/INST]",
    "max_tokens": 512,
    "temperature": 0.7
})

response = bedrock.invoke_model(
    modelId='mistral.mistral-large-2402-v1:0',
    body=body,
    contentType='application/json',
    accept='application/json'
)

result = json.loads(response['body'].read())

# Mistral returns generated text inside the 'outputs' list
poem = result['outputs'][0]['text']
print(poem)
