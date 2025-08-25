# 必要なライブラリをインポート
import requests
import boto3
import os, json, time, uuid
from dotenv import load_dotenv

# .envファイルから環境変数をロード
load_dotenv(override=True)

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

if "text/event-stream" in response.get("contentType", ""):
    content = []
    for line in response["response"].iter_lines(chunk_size=1):
        if line:
            line = line.decode("utf-8")
            if line.startswith("data: "):
                line = line[6:]
                print(line)
                content.append(line)
    print("\n".join(content))
else:
    try:
        events = []
        for event in response.get("response", []):
            events.append(event)
    except Exception as e:
        events = [f"Error reading EventStream: {e}"]
    print(json.loads(events[0].decode("utf-8")))
