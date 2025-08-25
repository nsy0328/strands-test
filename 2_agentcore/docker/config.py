"""
設定管理モジュール
環境変数から設定を読み込み、アプリケーション全体で使用する設定を管理します。
"""

import os
import base64
from typing import Optional
from dotenv import load_dotenv
import logging

# .envファイルから環境変数を読み込み（ファイルが存在しない場合はスキップ）
try:
    load_dotenv()
except Exception:
    pass


class LangfuseConfig:
    """Langfuse関連の設定"""
    
    def __init__(self):
        self.public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
        self.secret_key = os.getenv("LANGFUSE_SECRET_KEY")
        self.host = os.getenv("LANGFUSE_HOST", "https://us.cloud.langfuse.com")
        
        if not self.public_key or not self.secret_key:
            raise ValueError("LANGFUSE_PUBLIC_KEY and LANGFUSE_SECRET_KEY must be set")
    
    @property
    def otel_endpoint(self) -> str:
        """OpenTelemetryエンドポイントを取得"""
        return f"{self.host}/api/public/otel"
    
    @property
    def auth_token(self) -> str:
        """認証トークンを生成"""
        credentials = f"{self.public_key}:{self.secret_key}"
        return base64.b64encode(credentials.encode()).decode()

class TavilyConfig:
    """Tavily関連の設定"""
    
    def __init__(self):
        self.api_key = os.getenv("TAVILY_API_KEY")
        if not self.api_key:
            print("警告: TAVILY_API_KEYが設定されていません。Web検索機能は利用できません。")
        
        # MCPサーバーのコマンド設定
        self.mcp_command = ["npx", "-y", "tavily-mcp@latest"]
        self.mcp_env = {"TAVILY_API_KEY": self.api_key} if self.api_key else {}

class Config:
    """アプリケーション全体の設定を管理するクラス"""
    
    def __init__(self):
        self.langfuse = LangfuseConfig()
        self.tavily = TavilyConfig()
    
    def setup_environment(self):
        """環境変数を設定"""
        logger = logging.getLogger()
        # 必須環境変数リスト
        required_env_vars = [
            "TAVILY_API_KEY",
            "LANGFUSE_PUBLIC_KEY",
            "LANGFUSE_SECRET_KEY",
            "LANGFUSE_HOST",
        ]
        missing_vars = [var for var in required_env_vars if not os.environ.get(var)]
        if missing_vars:
            logger.warning(f"以下の環境変数が設定されていません: {', '.join(missing_vars)}")

        # Langfuse設定
        os.environ["LANGFUSE_PUBLIC_KEY"] = self.langfuse.public_key
        os.environ["LANGFUSE_SECRET_KEY"] = self.langfuse.secret_key
        os.environ["LANGFUSE_HOST"] = self.langfuse.host
        
        # OpenTelemetry設定
        os.environ["OTEL_EXPORTER_OTLP_ENDPOINT"] = self.langfuse.otel_endpoint
        os.environ["OTEL_EXPORTER_OTLP_HEADERS"] = f"Authorization=Basic {self.langfuse.auth_token}"

        # Tavily設定
        if self.tavily.api_key:
            os.environ["TAVILY_API_KEY"] = self.tavily.api_key

# グローバル設定インスタンス
config = Config() 
