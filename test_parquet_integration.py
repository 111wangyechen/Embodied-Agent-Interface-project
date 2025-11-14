#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试脚本：验证goal_interpreter与parquet数据加载器的集成
"""

import sys
import os
from goal_interpretation.goal_interpreter import GoalInterpreter

def test_basic_functionality():
    """
    测试基本功能是否正常
    """
    print("=== 测试基本功能 ===")
    interpreter = GoalInterpreter(use_data_loader=True)
    
    # 测试简单的自然语言转换
    test_texts = [
        "Open the door",
        "Turn on the light",
        "Move the chair to the kitchen"
    ]
    
    for text in test_texts:
        try:
            formula = interpreter.interpret(text)
            print(f"输入: {text}")
            print(f"生成公式: {formula}")
            print(f"是否有效: {formula.is_valid()}")
            print("-" * 50)
        except Exception as e:
            print(f"处理'{text}'时出错: {e}")
            print("-" * 50)

def test_dataset_integration(limit=5):
    """
    测试与parquet数据集的集成
    """
    print(f"=== 测试数据集集成 (限制 {limit} 个样本) ===")
    interpreter = GoalInterpreter(use_data_loader=True)
    
    try:
        # 测试从数据集解释
        results = interpreter.interpret_from_dataset(dataset="behavior", limit=limit)
        
        print(f"成功处理 {len(results)} 个样本")
        print("\n部分结果示例:")
        
        # 打印前3个结果作为示例
        for i, result in enumerate(results[:3]):
            print(f"\n样本 {i+1}:")
            print(f"自然语言: {result['natural_language']}")
            print(f"生成LTL: {result['generated_ltl']}")
            print(f"实际TL: {result['actual_tl'][:50]}..." if result['actual_tl'] else "实际TL: None")
            print(f"是否有效: {result['is_valid']}")
    
    except Exception as e:
        print(f"数据集集成测试失败: {e}")
        import traceback
        traceback.print_exc()

def test_comparison_functionality():
    """
    测试比较功能
    """
    print("=== 测试比较功能 ===")
    interpreter = GoalInterpreter(use_data_loader=True)
    
    try:
        # 使用少量样本进行测试
        stats = interpreter.compare_with_dataset(
            output_file="test_comparison.json",
            dataset="behavior",
            limit=10
        )
        
        print("\n比较功能测试成功!")
        print(f"统计信息: {stats}")
        print(f"结果已保存到 test_comparison.json")
    
    except Exception as e:
        print(f"比较功能测试失败: {e}")
        import traceback
        traceback.print_exc()

def main():
    """
    主测试函数
    """
    print("开始测试 goal_interpreter 与 parquet 数据集成...")
    print("=" * 60)
    
    # 测试基本功能
    test_basic_functionality()
    
    # 测试数据集集成
    test_dataset_integration(limit=3)
    
    # 测试比较功能
    test_comparison_functionality()
    
    print("=" * 60)
    print("测试完成!")

if __name__ == "__main__":
    main()