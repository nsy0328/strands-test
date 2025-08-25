# 必要なライブラリをインポート
from dotenv import load_dotenv
from strands import Agent, tool
from strands.models import BedrockModel
import boto3
from strands.tools.mcp import MCPClient
from strands.telemetry import StrandsTelemetry
from mcp import stdio_client, StdioServerParameters
from config import config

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

# MCPクライアントを作成
mcp = MCPClient(lambda: stdio_client(
    StdioServerParameters(
        command="npx", 
        args=[
            "-y",
            "mcp-remote",
            f"https://mcp.tavily.com/mcp/?tavilyApiKey={config.tavily.api_key}"
        ]
    )
))

with mcp:
    tools = mcp.list_tools_sync()
    print("tavily-mcp tools:", tools)
    agent = Agent(
        model=bedrock_model,
        tools=tools
    )
    prompt = """
    今日の神奈川県横浜市の天気を教えて。
    参考にしたURLも
    [1]https://~
    [2]https://~
    のような形で出して
    """
    agent(prompt)
