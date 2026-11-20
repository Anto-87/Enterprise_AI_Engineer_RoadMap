import boto3
import botocore.config
import json
import datetime as dt

def blog_generate_using_bedrock(blogtopic:str)-> str:
    prompt=f"""<s>[INST] Human:
    Write a 500 words blog on the topic {blogtopic} 
    Assistant:
    [/INST]"""

    body={
        "prompt": prompt,
        "max_tokens": 512,
        "temperature": 0.7
    }

    try:
        bedrock = boto3.client(
        service_name='bedrock-runtime',
        region_name='ap-southeast-2',
        config=botocore.config.Config(read_timeout=300, retries={'max_attempts': 3})
        )
        response = bedrock.invoke_model(
             modelId='mistral.mistral-large-2402-v1:0',
                body=json.dumps(body),
                contentType='application/json',
                accept='application/json'
        )
        result = json.loads(response['body'].read())
        blog = result['outputs'][0]['text']
        return blog
    except Exception as e:
        print(e)

def save_blog_details_s3(s3_key,s3_bucket,generate_blog):
    s3=boto3.client('s3')

    try:
        s3.put_object(Bucket = s3_bucket, Key = s3_key, Body =generate_blog )
        print("Code saved to s3")

    except Exception as e:
        print("Error when saving the code to s3")

def lambda_handler(event, context):
    event = json.loads(event['body'])
    blogtopic=event['blog_topic']
    generate_blog=blog_generate_using_bedrock(blogtopic=blogtopic)

    if generate_blog:
        current_time = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        s3_key=f"blog-output/blog-{current_time}.txt"
        s3_bucket = 'aws-bedrock-tutorial-2026_1'
        save_blog_details_s3(s3_key,s3_bucket,generate_blog)
    else:
        print("Blog not generated")

    return {
        'statusCode': 200,
        'body': json.dumps('Blog Generation is completed')
    }