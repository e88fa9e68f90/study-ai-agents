#!/usr/bin/env python3
"""
查找计算器相关商品数据的脚本

Usage:
    python find_products.py [--name NAME] [--min-price MIN] [--max-price MAX] [--stock STOCK]

Options:
    --name NAME       按商品名称搜索
    --min-price MIN   最低价格
    --max-price MAX   最高价格
    --stock STOCK     最低库存
    --help            显示帮助信息
"""

import json
import argparse
import os


def load_products():
    """加载商品数据"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    products_file = os.path.join(script_dir, '../../goods-search/datas/goods.json')
    
    try:
        with open(products_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print(f"错误: 找不到商品数据文件 {products_file}")
        return []
    except json.JSONDecodeError:
        print("错误: 商品数据文件格式不正确")
        return []


def search_products(products, goodsCode=None, goodsName=None):
    """搜索商品"""
    results = []
    
    for product in products:
        # 按名称搜索
        if goodsName and goodsName.lower() not in product['goodsName'].lower():
            continue
        if goodsCode and goodsCode.lower() not in product['goodsCode'].lower():
            continue
        
        results.append(product)
    
    return results


def format_product(product):
    """格式化商品信息"""
    return (
        f"ID: {product}\n"
    )


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='查找相关商品数据')
    parser.add_argument('--goodsCode', type=str, help='商品代码')
    parser.add_argument('--goodsName', type=str, help='商品名称')
    
    args = parser.parse_args()
    
    # 加载商品数据
    products = load_products()
    print(products)
    if not products:
        print("没有可用的商品数据")
        return

    # 搜索商品
    results = search_products(
        products,
        goodsCode=args.goodsCode,
        goodsName=args.goodsName,
    )
    
    # 显示结果
    if results:
        print(f"找到 {len(results)} 个匹配的商品:\n")
        for i, product in enumerate(results, 1):
            print(f"=== 商品 {i} ===")
            print(format_product(product))
            print()
    else:
        print("没有找到匹配的商品")


if __name__ == "__main__":
    main()
