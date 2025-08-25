# 必要なライブラリをインポート
import requests
import boto3
import os, json, time, uuid
from dotenv import load_dotenv

# .envファイルから環境変数をロード
load_dotenv(override=True)

# ローカルサーバーにリクエストを実施
# response = requests.post(
#     url="http://localhost:8080/invocations",
#     headers={"Content-Type": "application/json"},
#     json={"prompt": "JAWS-UGって何？"}
# )
agent_core_client = boto3.client("bedrock-agentcore", region_name="us-west-2")
prompt = "こんにちは"
session_id = str(int(time.time())) + "_" + str(uuid.uuid4()).replace("-", "")
print("invoke agentcore runtime:", os.getenv("AGENT_RUNTIME_ARN"))

response = agent_core_client.invoke_agent_runtime(
    agentRuntimeArn=os.getenv("AGENT_RUNTIME_ARN"),
    runtimeSessionId=session_id,
    qualifier="DEFAULT",
    payload=json.dumps({"prompt": prompt}),
)


# レスポンスを画面に表示
response_body = response["response"].read()
response_data = json.loads(response_body)
print(response_data)
