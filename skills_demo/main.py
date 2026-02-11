from deepagents import create_deep_agent
from deepagents.backends.filesystem import FilesystemBackend
from langchain_openai import ChatOpenAI
from token_counter import TokenCounter

def create_custom_agent():
    model = ChatOpenAI(
        model="qwen3-max-preview",
        api_key="xxxxxxxxxxxxxxxxxxx",
        base_url="https://tkcopilot.taikang.com/v1/tongyi",
        temperature=0.0,
        timeout=60,
        max_retries=2,
    )

    backend = FilesystemBackend(root_dir="D:/projects/python/demo_skills")

    deepAgent = create_deep_agent(
        model=model,
        system_prompt="你是一个有帮助的AI助手。",
        backend=backend,
        skills=["D:/projects/python/demo_skills/skills"],
    )

    return deepAgent


if __name__ == "__main__":
    agent = create_custom_agent()
    
    # 初始化 Token 计数器
    token_counter = TokenCounter(model="gpt-3.5-turbo")
    
    print("=== 测试1: 查看可用技能 ===")
    user_query = "使用 goods-search 技能查找泰享颐年相关的商品"
    
    # 计算输入 token
    input_tokens = token_counter.count_input_tokens(user_query)
    print(f"输入 Token: {input_tokens}")
    
    result = agent.invoke({
        "messages": [{"role": "user", "content": user_query}]
    })
    
    response = result["messages"][-1].content
    print(response)
    
    # 计算输出 token
    output_tokens = token_counter.count_output_tokens(response)
    print(f"输出 Token: {output_tokens}")
    print(f"本次请求总 Token: {input_tokens + output_tokens}")
    print("\n" + "="*50 + "\n")
    
    print("=== 测试2: 按代码搜索 ===")
    user_query = "使用 goods-search 技能查找商品代码为 TKYL2026YL001 的商品"
    
    # 计算输入 token
    input_tokens = token_counter.count_input_tokens(user_query)
    print(f"输入 Token: {input_tokens}")
    
    result = agent.invoke({
        "messages": [{"role": "user", "content": user_query}]
    })
    
    response = result["messages"][-1].content
    print(response)
    
    # 计算输出 token
    output_tokens = token_counter.count_output_tokens(response)
    print(f"输出 Token: {output_tokens}")
    print(f"本次请求总 Token: {input_tokens + output_tokens}")
    print("\n" + "="*50 + "\n")
    
    # 打印总统计
    print(token_counter.format_stats())

def test_demo():
    """
    测试一个demo
    """
    agent = create_custom_agent()

    print("=== 测试1: 查看可用技能 ===")
    result = agent.invoke({
        "messages": [{"role": "user", "content": "看下我有哪些技能？"}]
    })
    print("skils list ======= ", result["messages"][-1].content)
    print("\n" + "=" * 50 + "\n")

    print("=== 测试2: 使用 calculator 技能 ===")
    result = agent.invoke({
        "messages": [{"role": "user", "content": "计算 (123 + 456) * 2 - 100"}]
    })
    print(result["messages"][-1].content)
    print("\n" + "=" * 50 + "\n")

    print("=== 测试3: 使用 greeting 技能 ===")
    result = agent.invoke({
        "messages": [{"role": "user", "content": "你好"}]
    })
    print(result["messages"][-1].content)
    print("\n" + "=" * 50 + "\n")

    print("=== 测试4: 使用 hello 技能 ===")
    result = agent.invoke({
        "messages": [{"role": "user", "content": "打个招呼"}]
    })
    print(result["messages"][-1].content)