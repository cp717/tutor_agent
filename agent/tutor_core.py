from core.config import settings
from agent.knowledge_base import retriever

class SocraticTutorAgent:
    def __init__(self):
        self.persona = settings.TEACHER_PERSONA
        # 简单的内存字典模拟数据库状态
        self.student_sessions = {}

    def process_student_query(self, student_id: str, question: str) -> dict:
        # 初始化学生会话
        if student_id not in self.student_sessions:
            self.student_sessions[student_id] = []
            
        self.student_sessions[student_id].append({"role": "user", "content": question})
        
        # 1. 检索相关学科知识 (Mock RAG)
        context = retriever.search(question)
        
        # 2. 模拟 LLM 启发式推理过程
        reply_text = ""
        if "方程" in question or "解" in question:
            reply_text = "我看到你在解这个方程。要解出 x，我们通常需要把 x 单独留在一边。你觉得第一步我们应该怎么处理等式两边的数字呢？"
        elif "为什么" in question:
            reply_text = f"这是一个非常好的问题！根据资料库提示：{context}。基于这个定义，你认为主要原因可能是什么？大胆猜猜看！"
        else:
            reply_text = "很有趣的想法！你能再详细展开说说你的推导过程吗？"
            
        self.student_sessions[student_id].append({"role": "assistant", "content": reply_text})
        
        return {
            "thought_process": "识别到学生提问，已提取知识库，并转换为启发式反问。",
            "teacher_reply": reply_text,
            "retrieved_context": context
        }

tutor_agent = SocraticTutorAgent()
