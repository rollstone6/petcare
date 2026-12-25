"""宠物宝 (PetCare) — 配置"""
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "宠物宝 PetCare API"
    database_url: str = "sqlite:///./petcare.db"
    debug: bool = False
    api_prefix: str = "/api"
    jwt_secret: str = Field(min_length=32, pattern=r"\S", repr=False)
    cors_origins: str = "https://petcare.yjyblog.xyz,http://localhost:5173"
    # 微信小程序登录（wx.login code2session），从 .env 注入，勿提交明文
    wx_appid: str = ""
    wx_app_secret: str = ""
    # 火山方舟 AI 密钥：仅从 .env 注入（安全审计 2026-10：不再读取 ~/.hermes/config.yaml，
    # 避免 Web 进程能触达 Hermes 全局凭据）
    ark_api_key: str = ""

    class Config:
        env_file = ".env"
        hide_input_in_errors = True


settings = Settings()
