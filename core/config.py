import os

class Settings:
    # 教学大模型 API 配置
    LLM_API_KEY = os.getenv("LLM_API_KEY", "your-api-key")
    LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.example.com/v1")
    
    # 教学设定
    TEACHER_PERSONA = "你是一位耐心且专业的启发式导师。严格遵守：永远不要直接告诉学生最终答案，而是通过拆解问题和反问，引导他们自己推导出来。"

settings = Settings()
