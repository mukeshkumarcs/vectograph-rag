import json
import boto3


REGION = "us-east-1"

client = boto3.client(
    service_name="bedrock-runtime",
    region_name=REGION,
)


MODEL_ID = "anthropic.claude-3-haiku-20240307-v1:0"
# You can switch later to sonnet


def call_claude(prompt, temperature=0.1):

    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "messages": [
            {
                "role": "user",
                "content": prompt,
            }
        ],
        "max_tokens": 700,
        "temperature": temperature,
    }

    response = client.invoke_model(
        modelId=MODEL_ID,
        body=json.dumps(body),
    )

    raw = response["body"].read()

    data = json.loads(raw)

    return data["content"][0]["text"]
