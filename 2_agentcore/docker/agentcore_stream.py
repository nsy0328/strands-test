# 必要なライブラリをインポート

from bedrock_agentcore.runtime import BedrockAgentCoreApp # 追加
from bedrock_agentcore import RequestContext

from dotenv import load_dotenv
from strands import Agent, tool
from strands.models import BedrockModel
import boto3
from config import config
import os
from strands.telemetry import StrandsTelemetry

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

agent = Agent(
    model=bedrock_model,
)

# ---------- 以下、追加コード--------------

# AgentCoreのサーバーを作成
app = BedrockAgentCoreApp()

# エージェント呼び出し関数を、AgentCoreの開始点に設定
@app.entrypoint
async def invoke(payload: dict, context: RequestContext):
    """Process user input and return a response"""
    user_message = payload.get("prompt")
    agent_stream = agent.stream_async(user_message)
    async for event in agent_stream:
        if "event" in event:
            yield event


# AgentCoreサーバーを起動
app.run()
