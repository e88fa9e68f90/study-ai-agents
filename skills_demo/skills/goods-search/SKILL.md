---
name: goods-search
description: 查找和搜索商品信息的技能，支持按名称、代码等条件搜索商品数据
license: MIT
---

# Goods Search Skill

## When to Use
- 用户需要查找特定的商品信息
- 用户询问商品的详细描述
- 用户想了解商品的代码和名称对应关系

## How to Use
1. 确认用户的搜索需求
2. 运行 `search_goods.py` 脚本
3. 可选择使用以下参数：
   - `--name`：按商品名称搜索
   - `--code`：按商品代码搜索
   - `--limit`：限制返回结果数量
4. 返回搜索结果

## Examples

### Example 1: 按名称搜索
用户: "查找泰享颐年相关的商品"
操作: 运行 `python search_goods.py --name 泰享颐年`
结果: 显示所有名称包含"泰享颐年"的商品

### Example 2: 按代码搜索
用户: "查找商品代码为 TKYL2026YL001 的商品"
操作: 运行 `python search_goods.py --code TKYL2026YL001`
结果: 显示该商品的详细信息

## Notes
- 商品数据来源于 `datas/goods.json` 文件
- 支持模糊搜索
- 如果没有找到匹配的商品，返回提示信息