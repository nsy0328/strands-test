# 必要なライブラリをインポート
from dotenv import load_dotenv
from strands import Agent, tool
from strands.models import BedrockModel
import boto3
from config import config
import os
from strands.telemetry import StrandsTelemetry
from itertools import count

# config
config.setup_environment()
strands_telemetry = StrandsTelemetry().setup_otlp_exporter()


# Create a custom boto3 session
session = boto3.Session(region_name="us-west-2")

# Create a Bedrock model with the custom session
bedrock_model = BedrockModel(
    model_id="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
    boto_session=session
)

@tool
def counter(word: str, letter: str):
    ans = {}
    ans["count"] = word.lower().count(letter.lower())
    ans["word"] = word
    return ans

agent = Agent(
    model=bedrock_model,
    tools=[counter],
    trace_attributes={
        "session.id": "abc-1234", # Example session ID
        "user.id": "user-email-example@domain.com", # Example user ID
        "langfuse.tags": [
            "Agent-SDK-Example",
            "Strands-Project-Demo",
            "Observability-Tutorial"
        ]
    }
)

# エージェントを呼び出し
agent("Strandsの中にSはいくつある？")
