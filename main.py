from fastapi import FastAPI
from api.routes import tutor

app = FastAPI(
    title="AI Tutor Agent Engine",
    description="启发式智能教学大模型服务端",
    version="1.0.0"
)

# 注册教学交互路由
app.include_router(tutor.router, prefix="/api/v1/tutor", tags=["Teaching Agent"])

@app.get("/health")
async def health_check():
    return {"status": "online", "module": "AI Tutor Core"}
