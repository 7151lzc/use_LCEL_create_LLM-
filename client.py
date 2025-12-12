# client.py
import asyncio
from langserve import RemoteRunnable

# 连接到远程服务
remote_chain = RemoteRunnable("http://localhost:8000/translate")


def run_sync_examples():
    """同步调用示例"""
    print("=== 同步调用 ===")
    result = remote_chain.invoke({
        "target_language": "日语",
        "text": "Hello, World! 很高兴学习LangChain。"
    })
    print(f"翻译结果：{result}")
    print("-" * 30)


async def run_async_examples():
    """异步调用示例"""
    print("\n=== 异步调用 ===")
    async_result = await remote_chain.ainvoke({
        "target_language": "法语",
        "text": "This is a test."
    })
    print(f"异步翻译结果：{async_result}")

    print("\n=== 流式输出 ===")
    async for chunk in remote_chain.astream({
        "target_language": "西班牙语",
        "text": "Streaming is awesome!"
    }):
        print(chunk, end="", flush=True)
    print()

    print("\n=== 批量处理 ===")
    batch_inputs = [
        {"target_language": "德语", "text": "Good morning"},
        {"target_language": "韩语", "text": "Thank you"},
        {"target_language": "粤语", "text": "你好嗎"},
    ]
    batch_results = await remote_chain.abatch(batch_inputs)
    for i, result in enumerate(batch_results):
        print(f"结果 {i + 1}: {result}")


# 主函数，优化事件循环管理
async def main():
    run_sync_examples()  # 同步调用
    await run_async_examples()  # 异步调用


if __name__ == "__main__":
    # 使用asyncio.run()来正确启动和关闭事件循环
    asyncio.run(main())