# 必要なライブラリをインポート
from dotenv import load_dotenv
from strands import Agent
from strands.models import BedrockModel
import boto3

# Create a custom boto3 session
session = boto3.Session(region_name="us-west-2")

# Create a Bedrock model with the custom session
bedrock_model = BedrockModel(
    model_id="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
    boto_session=session
)

# エージェントを作成して起動

agent = Agent(
    model=bedrock_model,
)

agent("JAWS-UGって何？")
