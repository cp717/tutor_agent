# AI Tutor Agent (启发式教学引擎)

这是一个基于 FastAPI 和大语言模型（LLM）驱动的教学专用 AI Agent 脚手架。

## 核心特性
- **苏格拉底式教学法**：系统预设 Prompt 强制 Agent 不直接给出最终答案，而是通过追问引导学生思考。
- **学情记忆状态**：支持按 `student_id` 追踪上下文，模拟个性化教学进度。
- **知识点外挂 (Mock RAG)**：预留了外部知识库检索接口，用于准确回答特定学科问题。

## 快速启动
1. 安装依赖: `pip install -r requirements.txt`
2. 启动服务: `uvicorn main:app --reload --host 0.0.0.0 --port 8000`
3. 接口测试: 访问 `http://127.0.0.1:8000/docs` 使用 Swagger UI 调试。
