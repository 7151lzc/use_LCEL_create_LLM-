
from dotenv import load_dotenv
import os

load_dotenv()


from langchain_zhipu import ChatZhipuAI

# 使用新的环境变量名，例如 ZHIPUAI_API_KEY
model = ChatZhipuAI(
    model="glm-4",  # 智谱最新的主力模型
    api_key=os.getenv("ZHIPUAI_API_KEY")  # 请在.env文件中配置此变量
)

# # 测试调用
# response = model.invoke("你好，请用Python写一个快速排序算法")
# print(response.content)