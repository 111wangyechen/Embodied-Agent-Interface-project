#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
目标解释模块测试文件
验证自然语言到LTL转换的功能正确性
"""

import unittest
from goal_interpretation import GoalInterpreter, LTLFormula
from goal_interpretation.nlp_parser import NLPParser
from goal_interpretation.ltl_generator import LTLGenerator
from goal_interpretation.ltl_validator import LTLValidator


class TestGoalInterpretation(unittest.TestCase):
    """
    目标解释模块的测试用例类
    """
    
    def setUp(self):
        """
        每个测试前的初始化
        """
        # 初始化各个组件
        self.interpreter = GoalInterpreter()
        self.nlp_parser = NLPParser()
        self.ltl_generator = LTLGenerator()
        self.ltl_validator = LTLValidator()
    
    def test_basic_proposition(self):
        """
        测试基本命题的转换
        """
        # 简单的动宾结构
        text = "到达厨房"
        ltl_formula = self.interpreter.interpret(text)
        
        # 验证公式是否有效
        is_valid, error_msg = self.ltl_validator.is_valid(ltl_formula.formula)
        self.assertTrue(is_valid, f"生成的LTL公式无效: {error_msg}")
        
        # 检查是否包含关键词
        self.assertIn("到达", ltl_formula.formula or "")
    
    def test_sequential_tasks(self):
        """
        测试顺序任务的转换
        """
        # 顺序任务描述
        text = "先打开门，然后进入房间"
        ltl_formula = self.interpreter.interpret(text)
        
        # 验证公式是否有效
        is_valid, error_msg = self.ltl_validator.is_valid(ltl_formula.formula)
        self.assertTrue(is_valid, f"生成的LTL公式无效: {error_msg}")
        
        # 检查是否包含顺序操作符
        self.assertIn("F", ltl_formula.formula or "")
        self.assertIn("->", ltl_formula.formula or "")
    
    def test_conditional_tasks(self):
        """
        测试条件任务的转换
        """
        # 条件任务描述
        text = "如果看到红灯，就停止前进"
        ltl_formula = self.interpreter.interpret(text)
        
        # 验证公式是否有效
        is_valid, error_msg = self.ltl_validator.is_valid(ltl_formula.formula)
        self.assertTrue(is_valid, f"生成的LTL公式无效: {error_msg}")
        
        # 检查是否包含条件操作符
        self.assertIn("G", ltl_formula.formula or "")
        self.assertIn("->", ltl_formula.formula or "")
    
    def test_parallel_tasks(self):
        """
        测试并行任务的转换
        """
        # 并行任务描述
        text = "同时打开窗户和关闭门"
        ltl_formula = self.interpreter.interpret(text)
        
        # 验证公式是否有效
        is_valid, error_msg = self.ltl_validator.is_valid(ltl_formula.formula)
        self.assertTrue(is_valid, f"生成的LTL公式无效: {error_msg}")
        
        # 检查是否包含并行操作符
        self.assertIn("&", ltl_formula.formula or "")
    
    def test_temporal_operators(self):
        """
        测试时间操作符的转换
        """
        # 测试各种时间操作符
        temporal_tasks = [
            ("最终到达目的地", "F"),  # 最终
            ("总是保持安全", "G"),    # 总是
        ]
        
        for text, expected_op in temporal_tasks:
            with self.subTest(text=text):
                ltl_formula = self.interpreter.interpret(text)
                
                # 验证公式是否有效
                is_valid, error_msg = self.ltl_validator.is_valid(ltl_formula.formula)
                self.assertTrue(is_valid, f"生成的LTL公式无效: {error_msg}")
                
                # 检查是否包含预期的时间操作符
                self.assertIn(expected_op, ltl_formula.formula or "")
    
    def test_complex_tasks(self):
        """
        测试复杂任务的转换
        """
        # 复杂任务描述（结合多种结构）
        text = "先检查环境是否安全，如果安全就前进到桌子，然后拿起钥匙"
        ltl_formula = self.interpreter.interpret(text)
        
        # 验证公式是否有效
        is_valid, error_msg = self.ltl_validator.is_valid(ltl_formula.formula)
        self.assertTrue(is_valid, f"生成的LTL公式无效: {error_msg}")
        
        # 检查是否包含多种操作符
        self.assertIn("F", ltl_formula.formula or "")
        self.assertIn("G", ltl_formula.formula or "")
        self.assertIn("->", ltl_formula.formula or "")
    
    def test_nlp_parser(self):
        """
        测试NLP解析器功能
        """
        # 测试不同类型的输入
        test_inputs = [
            "到达厨房",
            "先打开门，然后进入房间",
            "如果看到红灯，就停止前进",
        ]
        
        for text in test_inputs:
            with self.subTest(text=text):
                semantics = self.nlp_parser.parse(text)
                
                # 检查解析结果是否包含必要信息
                self.assertIn("original_text", semantics)
                self.assertIn("task_type", semantics)
                self.assertIsInstance(semantics["actions"], list)
                self.assertIsInstance(semantics["objects"], list)
    
    def test_ltl_generator(self):
        """
        测试LTL生成器功能
        """
        # 测试不同类型的语义结构
        test_semantics = [
            {"structure": "simple", "propositions": ["到达_厨房"]},
            {"structure": "sequential", "propositions": ["打开_门", "进入_房间"]},
            {"structure": "conditional", "conditions": ["看到_红灯"], "actions": ["停止"], "objects": ["前进"]},
        ]
        
        for semantics in test_semantics:
            with self.subTest(semantics=semantics):
                ltl_formula = self.ltl_generator.generate(semantics)
                
                # 验证生成的公式是否有效
                is_valid, error_msg = self.ltl_validator.is_valid(ltl_formula)
                self.assertTrue(is_valid, f"生成的LTL公式无效: {error_msg}")
    
    def test_ltl_validator(self):
        """
        测试LTL验证器功能
        """
        # 测试有效的LTL公式
        valid_formulas = [
            "到达_厨房",
            "F(到达_厨房)",
            "G(安全)",
            "F(打开_门 -> F(进入_房间))",
            "G(看到_红灯 -> F(停止_前进))",
            "F(打开_窗户) & F(关闭_门)",
        ]
        
        for formula in valid_formulas:
            with self.subTest(formula=formula):
                is_valid, error_msg = self.ltl_validator.is_valid(formula)
                self.assertTrue(is_valid, f"有效的LTL公式被错误标记为无效: {formula}, 错误: {error_msg}")
        
        # 测试无效的LTL公式
        invalid_formulas = [
            "",  # 空公式
            "(F(到达_厨房",  # 括号不匹配
            "F#到达_厨房",  # 无效字符
            "->到达_厨房",  # 缺少左边操作数
        ]
        
        for formula in invalid_formulas:
            with self.subTest(formula=formula):
                is_valid, error_msg = self.ltl_validator.is_valid(formula)
                self.assertFalse(is_valid, f"无效的LTL公式被错误标记为有效: {formula}")
    
    def test_ltl_formula_class(self):
        """
        测试LTLFormula类的功能
        """
        # 创建LTL公式对象
        formula_str = "F(到达_厨房)"
        semantics = {"original_text": "到达厨房", "propositions": ["到达_厨房"]}
        ltl_formula = LTLFormula(formula_str, semantics)
        
        # 测试基本属性
        self.assertEqual(ltl_formula.formula, formula_str)
        self.assertEqual(ltl_formula.semantics, semantics)
        
        # 测试字符串表示
        self.assertIn(formula_str, str(ltl_formula))
    
    def test_integration(self):
        """
        测试整个流程的集成
        """
        # 综合测试用例
        test_cases = [
            "到达厨房",
            "先打开门，然后进入房间",
            "如果看到红灯，就停止前进",
            "同时打开窗户和关闭门",
            "最终到达目的地",
            "总是保持安全",
        ]
        
        for text in test_cases:
            with self.subTest(text=text):
                # 完整流程
                ltl_formula = self.interpreter.interpret(text)
                
                # 验证结果
                self.assertIsInstance(ltl_formula, LTLFormula)
                is_valid, error_msg = self.ltl_validator.is_valid(ltl_formula.formula)
                self.assertTrue(is_valid, f"生成的LTL公式无效: {error_msg}")


if __name__ == "__main__":
    # 运行所有测试
    unittest.main()