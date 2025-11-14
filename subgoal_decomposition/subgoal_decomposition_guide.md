# 子目标分解算法使用指南

## 概述

子目标分解算法是EAI挑战项目的核心模块之一，负责将复杂的LTL公式分解为可执行的子目标序列。本模块支持多种分解策略，并提供完整的验证、优化和分析功能。

## 快速开始

### 基本使用

```python
from subgoal_ltl_integration import SubgoalLTLIntegration

# 创建集成接口
integration = SubgoalLTLIntegration()

# 处理自然语言目标
natural_goal = "机器人应该先检查传感器状态，然后移动到目标位置"
result = integration.process_goal(natural_goal)

# 查看结果
print(f"LTL公式: {result.ltl_formula.formula}")
print(f"子目标数量: {len(result.decomposition_result.subgoals)}")
```

### 处理LTL公式

```python
# 直接处理LTL公式
ltl_formula = "F (G (p -> X q))"
result = integration.process_ltl_formula(ltl_formula)

# 查看分解结果
for subgoal in result.decomposition_result.subgoals:
    print(f"{subgoal.id}: {subgoal.description}")
    print(f"  LTL: {subgoal.ltl_formula}")
    print(f"  类型: {subgoal.subgoal_type.value}")
    print(f"  成本: {subgoal.estimated_cost}")
```

## 核心功能

### 1. 分解策略

系统支持四种分解策略：

#### 时序层次分解 (Temporal Hierarchical)
```python
from subgoal_decomposer import DecompositionStrategy

integration.subgoal_decomposer.set_strategy(DecompositionStrategy.TEMPORAL_HIERARCHICAL)
result = integration.process_ltl_formula("F (G (p -> X q))")
```

#### 任务依赖分解 (Dependency Based)
```python
integration.subgoal_decomposer.set_strategy(DecompositionStrategy.DEPENDENCY_BASED)
result = integration.process_ltl_formula("(p U q) && (q -> r)")
```

#### 语义聚类分解 (Semantic Clustering)
```python
integration.subgoal_decomposer.set_strategy(DecompositionStrategy.SEMANTIC_CLUSTERING)
result = integration.process_ltl_formula("(p && q) U (r || s)")
```

#### 混合分解 (Mixed)
```python
integration.subgoal_decomposer.set_strategy(DecompositionStrategy.MIXED)
result = integration.process_ltl_formula("F (G (p -> X q) && (r U s))")
```

### 2. 验证和优化

```python
# 启用验证和优化
result = integration.process_goal(
    natural_goal,
    validate=True,    # 启用验证
    optimize=True,    # 启用优化
    analyze=True      # 启用分析
)

# 查看验证问题
for issue in result.validation_issues:
    print(f"[{issue.severity}] {issue.message}")
    if issue.suggestion:
        print(f"  建议: {issue.suggestion}")

# 查看优化结果
if result.optimization_result:
    print(f"性能提升: {result.optimization_result.performance_gain}%")
    for improvement in result.optimization_result.improvements:
        print(f"  - {improvement}")
```

### 3. 复杂度分析

```python
# 查看复杂度分析
if result.analysis_result:
    analysis = result.analysis_result
    print(f"整体复杂度: {analysis['overall_complexity']}")
    print(f"子目标数量: {analysis['subgoal_count']}")
    print(f"最大深度: {analysis['max_depth']}")
    print(f"依赖复杂度: {analysis['dependency_complexity']:.2f}")
    
    print("建议:")
    for rec in analysis['recommendations']:
        print(f"  - {rec}")
```

### 4. 策略比较

```python
# 比较不同策略的效果
ltl_formula = "F (G (p -> X q))"
strategy_results = integration.compare_strategies(ltl_formula)

for strategy, result in strategy_results.items():
    print(f"策略 {strategy}:")
    print(f"  子目标数量: {len(result.decomposition_result.subgoals)}")
    print(f"  总成本: {result.decomposition_result.total_cost}")
    print(f"  验证问题: {len(result.validation_issues)}")
```

### 5. 批量处理

```python
# 批量处理多个目标
goals = [
    "机器人应该先检查传感器状态",
    "然后移动到目标位置",
    "最后完成任务报告"
]

results = integration.batch_process_goals(goals)

for i, result in enumerate(results):
    print(f"目标 {i+1}: {result.original_goal}")
    print(f"  子目标: {len(result.decomposition_result.subgoals)}")
    print(f"  状态: {'成功' if not result.metadata.get('error') else '失败'}")
```

### 6. 执行计划生成

```python
# 生成执行计划
plan = integration.generate_execution_plan(result)

print(f"执行计划:")
print(f"  总成本: {plan['total_cost']}")
print(f"  预计时间: {plan['estimated_duration']} 分钟")
print(f"  执行阶段: {len(plan['phases'])}")

for i, phase in enumerate(plan['phases']):
    print(f"  阶段 {i+1}: {phase['name']}")
    print(f"    子目标: {len(phase['subgoals'])}")
    print(f"    成本: {phase['cost']}")
    print(f"    预计时间: {phase['estimated_duration']} 分钟")
```

## 高级功能

### 1. 自定义参数

```python
# 自定义分解参数
result = integration.process_goal(
    natural_goal,
    max_depth=5,        # 最大分解深度
    max_subgoals=20     # 最大子目标数量
)
```

### 2. 结果导出

```python
# 导出为JSON格式
json_result = integration.export_result(result, 'json')
with open('result.json', 'w', encoding='utf-8') as f:
    f.write(json_result)

# 导出为文本格式
text_result = integration.export_result(result, 'text')
with open('result.txt', 'w', encoding='utf-8') as f:
    f.write(text_result)

# 导出为HTML格式
html_result = integration.export_result(result, 'html')
with open('result.html', 'w', encoding='utf-8') as f:
    f.write(html_result)
```

### 3. 单独使用组件

```python
from subgoal_decomposer import SubgoalDecomposer, DecompositionStrategy
from subgoal_validator import SubgoalValidator
from subgoal_optimizer import SubgoalOptimizer
from subgoal_analyzer import SubgoalAnalyzer

# 单独使用分解器
decomposer = SubgoalDecomposer()
decomposer.set_strategy(DecompositionStrategy.TEMPORAL_HIERARCHICAL)
result = decomposer.decompose(ltl_formula)

# 单独使用验证器
validator = SubgoalValidator()
issues = validator.validate_decomposition(result)

# 单独使用优化器
optimizer = SubgoalOptimizer()
if issues:
    optimization_result = optimizer.optimize_decomposition(result, issues)

# 单独使用分析器
analyzer = SubgoalAnalyzer()
analysis = analyzer.analyze_complexity(result)
```

## 实际应用场景

### 1. 机器人导航

```python
# 机器人导航任务
navigation_goals = [
    "机器人需要从A点移动到B点，同时避开障碍物",
    "机器人应该先充电，然后执行任务，最后返回充电站",
    "在紧急情况下，机器人应该立即停止所有操作"
]

for goal in navigation_goals:
    result = integration.process_goal(goal)
    plan = integration.generate_execution_plan(result)
    
    print(f"导航任务: {goal}")
    print(f"执行阶段: {len(plan['phases'])}")
    print(f"预计时间: {plan['estimated_duration']} 分钟")
```

### 2. 任务规划

```python
# 复杂任务规划
complex_task = """
系统需要：
1. 持续监控环境状态
2. 在检测到异常时立即响应
3. 定期生成状态报告
4. 在完成所有任务后进入休眠模式
"""

result = integration.process_goal(complex_task)
analysis = result.analysis_result

print(f"任务复杂度: {analysis['overall_complexity']}")
print(f"建议的执行策略:")
for rec in analysis['recommendations']:
    print(f"  - {rec}")
```

### 3. 验证和调试

```python
# 验证LTL公式的可分解性
test_formulas = [
    "F (G p)",           # 最终全局
    "G (F p)",           # 全局最终
    "(p U q) && (r U s)", # 双重直到
    "X (p && F q)"       # 下一个状态
]

for formula in test_formulas:
    try:
        result = integration.process_ltl_formula(formula)
        print(f"✓ {formula}: 可分解 ({len(result.decomposition_result.subgoals)} 个子目标)")
    except Exception as e:
        print(f"✗ {formula}: 分解失败 ({str(e)})")
```

## 性能优化建议

### 1. 选择合适的分解策略

- **时序层次分解**: 适合有明显时间顺序的任务
- **任务依赖分解**: 适合有明确依赖关系的任务
- **语义聚类分解**: 适合相似操作较多的任务
- **混合分解**: 适合复杂的多层次任务

### 2. 合理设置参数

```python
# 简单任务
result = integration.process_goal(
    simple_goal,
    max_depth=3,
    max_subgoals=10
)

# 复杂任务
result = integration.process_goal(
    complex_goal,
    max_depth=6,
    max_subgoals=30
)
```

### 3. 批量处理优化

```python
# 对于大量目标，使用批量处理
goals = [f"任务 {i}" for i in range(100)]
results = integration.batch_process_goals(goals)

# 统计结果
successful = sum(1 for r in results if not r.metadata.get('error'))
failed = len(results) - successful

print(f"成功: {successful}, 失败: {failed}")
```

## 错误处理

### 1. 常见错误类型

```python
try:
    result = integration.process_goal(natural_goal)
except ValueError as e:
    print(f"输入错误: {str(e)}")
except RuntimeError as e:
    print(f"运行时错误: {str(e)}")
except Exception as e:
    print(f"未知错误: {str(e)}")
```

### 2. 验证问题处理

```python
result = integration.process_goal(natural_goal, validate=True)

# 检查验证问题
error_issues = [i for i in result.validation_issues if i.severity == 'error']
warning_issues = [i for i in result.validation_issues if i.severity == 'warning']

if error_issues:
    print("发现严重错误:")
    for issue in error_issues:
        print(f"  - {issue.message}")
        print(f"    建议: {issue.suggestion}")

if warning_issues:
    print("发现警告:")
    for issue in warning_issues:
        print(f"  - {issue.message}")
```

## 扩展开发

### 1. 自定义分解策略

```python
from subgoal_decomposer import SubgoalDecomposer, DecompositionStrategy

class CustomDecomposer(SubgoalDecomposer):
    def _custom_decompose(self, ltl_formula, depth=0, max_depth=5):
        # 实现自定义分解逻辑
        pass

# 使用自定义分解器
custom_decomposer = CustomDecomposer()
integration.subgoal_decomposer = custom_decomposer
```

### 2. 自定义验证规则

```python
from subgoal_validator import SubgoalValidator, ValidationIssue

class CustomValidator(SubgoalValidator):
    def validate_custom_rule(self, subgoal):
        # 实现自定义验证逻辑
        if some_condition:
            return ValidationIssue(
                severity='warning',
                message='自定义验证问题',
                subgoal_id=subgoal.id,
                suggestion='自定义建议'
            )
        return None

# 使用自定义验证器
custom_validator = CustomValidator()
integration.validator = custom_validator
```

## 测试和调试

### 1. 运行测试

```bash
# 运行完整测试套件
python test_subgoal_decomposition.py

# 运行特定测试类
python -m unittest test_subgoal_decomposition.TestSubgoalDecomposer

# 运行特定测试方法
python -m unittest test_subgoal_decomposition.TestSubgoalDecomposer.test_temporal_decomposition
```

### 2. 调试模式

```python
import logging

# 启用详细日志
logging.basicConfig(level=logging.DEBUG)

# 创建调试版本的集成接口
integration = SubgoalLTLIntegration()

# 处理目标并查看详细日志
result = integration.process_goal(natural_goal)
```

## 常见问题

### Q1: 如何选择合适的分解策略？
A1: 根据任务特性选择：
- 时序性强的任务选择时序层次分解
- 依赖关系复杂的任务选择任务依赖分解
- 相似操作多的任务选择语义聚类分解
- 不确定时选择混合分解

### Q2: 分解结果包含过多子目标怎么办？
A2: 可以：
- 降低max_depth参数
- 降低max_subgoals参数
- 启用优化功能
- 选择更简单的分解策略

### Q3: 验证出现很多错误怎么办？
A3: 可以：
- 检查输入的LTL公式语法
- 查看具体的错误信息和建议
- 尝试不同的分解策略
- 使用优化功能自动修复

### Q4: 性能如何优化？
A4: 可以：
- 选择合适的分解策略
- 合理设置max_depth和max_subgoals
- 使用批量处理
- 启用缓存机制

## 总结

子目标分解算法提供了完整的LTL公式分解解决方案，支持多种策略、验证、优化和分析功能。通过合理使用这些功能，可以有效地将复杂的时序逻辑分解为可执行的子目标序列。

更多详细信息请参考：
- API文档：各模块的详细API说明
- 测试用例：test_subgoal_decomposition.py
- 技术文档：docs/technical/技术指导文档.md