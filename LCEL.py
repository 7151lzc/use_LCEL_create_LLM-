from dotenv import load_dotenv
import os
from langchain_zhipu import ChatZhipuAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. 加载环境变量和模型（这部分你已熟悉）
load_dotenv()
model = ChatZhipuAI(model="glm-4", api_key=os.getenv("ZHIPUAI_API_KEY"))

# 2. 定义提示模板（替代手动创建System/HumanMessage）
#    模板支持变量，更加灵活和可复用
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一位专业的翻译官。请将用户输入翻译成{target_language}，并保持原意。"),
    ("user", "{text}")
])

# 3. 定义输出解析器（将模型的复杂响应转换为纯文本字符串）
output_parser = StrOutputParser()

# 4. 🔥 使用 LCEL 的管道操作符 `|` 创建链
#    这是最关键的一步，它定义了数据流的走向：prompt -> model -> output_parser
chain = prompt | model | output_parser

# 5. 调用链（传入一个字典，键对应模板中的变量名）
result = chain.invoke({
    "target_language": "日语",
    "text": "你好，世界！"
})
print(result)  # 预期输出：こんにちは、世界！