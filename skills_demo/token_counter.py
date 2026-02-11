#!/usr/bin/env python3
"""
Token 消耗计算工具

用于计算大语言模型的 token 消耗，支持输入输出的 token 统计。
"""

import tiktoken
from typing import Dict, List, Any, Optional


class TokenCounter:
    """Token 计数器"""
    
    def __init__(self, model: str = "gpt-3.5-turbo"):
        """
        初始化 Token 计数器
        
        Args:
            model: 模型名称，用于选择正确的 tokenizer
        """
        try:
            self.tokenizer = tiktoken.encoding_for_model(model)
        except KeyError:
            # 如果模型不存在，使用默认的 cl100k_base
            self.tokenizer = tiktoken.get_encoding("cl100k_base")
        
        self.model = model
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_tokens = 0
        self.requests = 0
    
    def count_input_tokens(self, text: str) -> int:
        """
        计算输入文本的 token 数
        
        Args:
            text: 输入文本
            
        Returns:
            token 数量
        """
        tokens = len(self.tokenizer.encode(text))
        self.total_input_tokens += tokens
        self.total_tokens += tokens
        return tokens
    
    def count_output_tokens(self, text: str) -> int:
        """
        计算输出文本的 token 数
        
        Args:
            text: 输出文本
            
        Returns:
            token 数量
        """
        tokens = len(self.tokenizer.encode(text))
        self.total_output_tokens += tokens
        self.total_tokens += tokens
        self.requests += 1
        return tokens
    
    def count_message_tokens(self, messages: List[Dict[str, str]]) -> int:
        """
        计算消息列表的 token 数
        
        Args:
            messages: 消息列表，每个消息包含 role 和 content
            
        Returns:
            token 数量
        """
        total = 0
        for message in messages:
            # 每条消息的基础 token 数
            total += 4  # 消息分隔符
            for key, value in message.items():
                total += len(self.tokenizer.encode(value))
                if key == "name":
                    total += -1  # name 字段的特殊处理
        total += 2  # 结束标记
        return total
    
    def reset(self):
        """重置统计数据"""
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_tokens = 0
        self.requests = 0
    
    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计数据
        
        Returns:
            统计数据字典
        """
        return {
            "model": self.model,
            "total_input_tokens": self.total_input_tokens,
            "total_output_tokens": self.total_output_tokens,
            "total_tokens": self.total_tokens,
            "requests": self.requests,
            "average_tokens_per_request": self.total_tokens / self.requests if self.requests > 0 else 0
        }
    
    def format_stats(self) -> str:
        """
        格式化统计数据
        
        Returns:
            格式化的统计信息
        """
        stats = self.get_stats()
        return (
            f"=== Token 消耗统计 ===\n"
            f"模型: {stats['model']}\n"
            f"输入 Token: {stats['total_input_tokens']}\n"
            f"输出 Token: {stats['total_output_tokens']}\n"
            f"总 Token: {stats['total_tokens']}\n"
            f"请求次数: {stats['requests']}\n"
            f"平均每次请求 Token: {stats['average_tokens_per_request']:.2f}\n"
            "===================="
        )


def calculate_tokens(text: str, model: str = "gpt-3.5-turbo") -> int:
    """
    快速计算文本的 token 数
    
    Args:
        text: 要计算的文本
        model: 模型名称
        
    Returns:
        token 数量
    """
    try:
        tokenizer = tiktoken.encoding_for_model(model)
    except KeyError:
        tokenizer = tiktoken.get_encoding("cl100k_base")
    return len(tokenizer.encode(text))


def calculate_message_tokens(messages: List[Dict[str, str]], model: str = "gpt-3.5-turbo") -> int:
    """
    快速计算消息列表的 token 数
    
    Args:
        messages: 消息列表
        model: 模型名称
        
    Returns:
        token 数量
    """
    try:
        tokenizer = tiktoken.encoding_for_model(model)
    except KeyError:
        tokenizer = tiktoken.get_encoding("cl100k_base")
    
    total = 0
    for message in messages:
        total += 4
        for key, value in message.items():
            total += len(tokenizer.encode(value))
            if key == "name":
                total += -1
    total += 2
    return total
