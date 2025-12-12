# serve.py
from fastapi import FastAPI
from langserve import add_routes
from dotenv import load_dotenv
import os

# --- 第一部分：定义我们构建的链 (复用之前的代码) ---
load_dotenv()  # 加载环境变量

# 1. 导入必要的模块
from langchain_zhipu import ChatZhipuAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 2. 初始化模型（确保.env文件中有 ZHIPUAI_API_KEY）
model = ChatZhipuAI(model="glm-4", api_key=os.getenv("ZHIPUAI_API_KEY"))

# 3. 构建一个具体的链。例如，我们构建一个翻译链。
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一位专业的翻译官。请将用户输入翻译成{target_language}，并保持原意。"),
    ("user", "{text}")
])
output_parser = StrOutputParser()

# 这是我们即将提供服务的链
chain = prompt | model | output_parser

# --- 第二部分：创建FastAPI应用 ---
# 创建应用实例，并添加一个标题，方便在API文档中识别
app = FastAPI(
    title="LangChain 翻译服务",
    version="1.0",
    description="一个简单的将文本翻译成目标语言的AI服务"
)

# --- 第三部分：为我们的链添加路由 ---
# 通过 `add_routes` 函数，将链挂载到指定的API路径下。
# 这里我们挂载到 `/translate`，你也可以用根路径 `/`。
add_routes(
    app,  # FastAPI应用实例
    chain, # 要提供服务的链
    path="/translate"  # 访问链的API路径
)

# 可选：添加一个根路径的欢迎页面，方便测试服务是否启动
@app.get("/")
async def root():
    return {"message": "欢迎使用LangChain服务，请访问 /docs 查看API文档"}

# 可选：如果你想直接运行此文件启动服务器（`python serve.py`），需要以下代码
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) # 服务器将在本地 8000 端口运行