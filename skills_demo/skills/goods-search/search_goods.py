#!/usr/bin/env python3
"""
查找商品信息的脚本

Usage:
    python search_goods.py [--name NAME] [--code CODE] [--limit LIMIT]

Options:
    --name NAME       按商品名称搜索
    --code CODE       按商品代码搜索
    --limit LIMIT     限制返回结果数量
    --help            显示帮助信息
"""

import json
import argparse
import os


def load_goods():
    """加载商品数据"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # 从当前技能的 datas 目录加载 goods.json
    goods_file = os.path.join(script_dir, 'datas', 'goods.json')
    
    try:
        with open(goods_file, 'r', encoding='utf-8') as f:
            goods = json.load(f)
        return goods
    except FileNotFoundError:
        print(f"错误: 找不到商品数据文件 {goods_file}")
        return []
    except json.JSONDecodeError:
        print("错误: 商品数据文件格式不正确")
        return []


def search_goods(goods, name=None, code=None, limit=20):
    """搜索商品"""
    results = []
    
    for item in goods:
        # 按代码搜索
        if code and code not in item.get('goodsCode', ''):
            continue
        
        # 按名称搜索
        if name and name.lower() not in item.get('goodsName', '').lower():
            continue
        
        results.append(item)
        
        # 限制结果数量
        if len(results) >= limit:
            break
    
    return results


def format_goods(item):
    """格式化商品信息"""
    return (
        f"商品代码: {item.get('goodsCode', 'N/A')}\n"
        f"商品名称: {item.get('goodsName', 'N/A')}\n"
        f"商品描述: {item.get('goodsDescription', 'N/A')}\n"
    )


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='查找商品信息')
    parser.add_argument('--name', type=str, help='按商品名称搜索')
    parser.add_argument('--code', type=str, help='按商品代码搜索')
    parser.add_argument('--limit', type=int, default=20, help='限制返回结果数量')
    
    args = parser.parse_args()
    
    # 加载商品数据
    goods = load_goods()
    
    if not goods:
        print("没有可用的商品数据")
        return
    
    # 搜索商品
    results = search_goods(
        goods,
        name=args.name,
        code=args.code,
        limit=args.limit
    )
    
    # 显示结果
    if results:
        print(f"找到 {len(results)} 个匹配的商品:\n")
        for i, item in enumerate(results, 1):
            print(f"=== 商品 {i} ===")
            print(format_goods(item))
            print()
    else:
        print("没有找到匹配的商品")


if __name__ == "__main__":
    main()
