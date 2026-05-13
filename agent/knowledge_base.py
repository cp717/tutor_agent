class KnowledgeRetriever:
    @staticmethod
    def search(query: str) -> str:
        """
        模拟 RAG (检索增强生成) 模块，检索学科知识库
        """
        if "牛顿第二定律" in query or "F=ma" in query:
            return "[知识库提取] 牛顿第二定律：物体的加速度跟物体所受的合外力成正比，跟物体的质量成反比。公式为 F=ma。"
        return "[知识库提取] 暂无相关特定领域知识，依赖通用常识解答。"

retriever = KnowledgeRetriever()
