from fastapi import APIRouter
from pydantic import BaseModel
from agent.tutor_core import tutor_agent

router = APIRouter()

class StudentRequest(BaseModel):
    student_id: str
    question: str
    subject: str = "general" # 例如: math, physics, coding

@router.post("/ask")
async def ask_tutor(request: StudentRequest):
    """
    学生向 AI 导师提问接口
    """
    response = tutor_agent.process_student_query(request.student_id, request.question)
    
    return {
        "code": 200,
        "data": response
    }
