#!/usr/bin/env python3
"""
测试 Token 计数器
"""

from token_counter import TokenCounter

# 测试 TokenCounter
print("=== 测试 Token 计数器 ===")
counter = TokenCounter(model="gpt-3.5-turbo")

# 测试输入 token 计数
input_text = "使用 goods-search 技能查找泰享颐年相关的商品"
input_tokens = counter.count_input_tokens(input_text)
print(f"输入文本: {input_text}")
print(f"输入 Token: {input_tokens}")
print()

# 测试输出 token 计数
output_text = "我找到了泰享颐年相关的商品信息，包括泰康泰享颐年养老年金保险（基础版）和泰康泰享颐年养老年金保险（尊享版）。"
output_tokens = counter.count_output_tokens(output_text)
print(f"输出文本: {output_text}")
print(f"输出 Token: {output_tokens}")
print(f"本次请求总 Token: {input_tokens + output_tokens}")
print()

# 打印统计信息
print(counter.format_stats())

print("\n=== 快速计算测试 ===")
from token_counter import calculate_tokens, calculate_message_tokens

# 快速计算文本 token
text = "这是一个测试文本，用于计算 token 数量。"
tokens = calculate_tokens(text)
print(f"文本 Token 数: {tokens}")

# 快速计算消息 token
messages = [
    {"role": "system", "content": "你是一个有帮助的AI助手。"},
    {"role": "user", "content": "你好，请问你能做什么？"}
]
message_tokens = calculate_message_tokens(messages)
print(f"消息 Token 数: {message_tokens}")
