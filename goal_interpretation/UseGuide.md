# 目标解释模块使用指南

本文档详细说明如何在embodied-agent-interface项目中集成和使用目标解释模块，将自然语言任务描述转换为LTL公式，用于智能体的任务规划和执行。

## 一、模块集成步骤

### 1. 复制模块文件

在Ubuntu环境中，将目标解释模块复制到embodied-agent-interface项目目录：

```bash
# 创建目标解释模块目录
mkdir -p /home/yeah/embodied-agent-interface/goal_interpretation

# 复制所有模块文件
cp -r /path/to/goal_interpretation/* /home/yeah/embodied-agent-interface/goal_interpretation/
```

### 2. 验证模块安装

执行以下命令验证模块是否成功安装：

```bash
cd /home/yeah/embodied-agent-interface
python -c "from goal_interpretation import GoalInterpreter; print('模块导入成功')"
```

如果输出"模块导入成功"，则表示安装成功。

### 3. 运行测试确保功能正常

```bash
cd /home/yeah/embodied-agent-interface
python -m goal_interpretation.test_goal_interpretation
```

## 二、在项目中的应用示例

### 1. 基础使用方法

在项目代码中导入并使用目标解释模块：

```python
from goal_interpretation import GoalInterpreter

# 创建解释器实例
interpreter = GoalInterpreter()

# 将自然语言任务转换为LTL公式
def get_ltl_goal(natural_language_task):
    try:
        ltl_formula = interpreter.interpret(natural_language_task)
        return ltl_formula.formula, ltl_formula.semantics
    except Exception as e:
        print(f"目标解释失败: {e}")
        return None, None

# 示例使用
task = "先移动到桌子旁边，然后拿起水杯"
ltl_formula, semantics = get_ltl_goal(task)
print(f"LTL公式: {ltl_formula}")
print(f"语义结构: {semantics}")
```

### 2. 与任务规划器集成

将目标解释模块与项目中的任务规划器集成：

```python
from goal_interpretation import GoalInterpreter

class AgentTaskManager:
    def __init__(self):
        self.goal_interpreter = GoalInterpreter()
        # 初始化其他组件...
    
    def process_natural_language_goal(self, natural_language):
        """
        处理自然语言目标描述，生成LTL公式并提交给规划器
        """
        # 解析自然语言为LTL公式
        ltl_formula = self.goal_interpreter.interpret(natural_language)
        
        # 将LTL公式转换为规划器所需的格式
        plan = self.generate_plan_from_ltl(ltl_formula.formula)
        
        return plan
    
    def generate_plan_from_ltl(self, ltl_formula):
        """
        将LTL公式转换为执行计划
        这里需要根据项目的规划器实现具体逻辑
        """
        # 实现LTL到执行计划的转换逻辑
        # ...
        return plan
```

### 3. 批处理多个目标

处理多个自然语言目标的示例：

```python
from goal_interpretation import GoalInterpreter

def batch_process_goals(goal_list):
    interpreter = GoalInterpreter()
    results = []
    
    for i, goal in enumerate(goal_list, 1):
        try:
            ltl_formula = interpreter.interpret(goal)
            results.append({
                'id': i,
                'original_goal': goal,
                'ltl_formula': ltl_formula.formula,
                'task_type': ltl_formula.semantics.get('task_type', '未知')
            })
        except Exception as e:
            print(f"处理目标 {i} 失败: {e}")
            results.append({
                'id': i,
                'original_goal': goal,
                'ltl_formula': None,
                'error': str(e)
            })
    
    return results

# 使用示例
goals = [
    "收集所有物品然后返回起点",
    "在不碰到障碍物的情况下到达终点",
    "先关灯，然后锁门，最后离开房间"
]

results = batch_process_goals(goals)
for result in results:
    print(f"目标 {result['id']}:")
    print(f"  原始描述: {result['original_goal']}")
    if 'error' in result:
        print(f"  处理失败: {result['error']}")
    else:
        print(f"  LTL公式: {result['ltl_formula']}")
        print(f"  任务类型: {result['task_type']}")
```

## 三、支持的自然语言模式

### 1. 基本任务类型

- **简单任务**：单一动作和对象
  ```
  例："到达厨房"
  生成LTL：F(at(kitchen))
  ```

- **顺序任务**：多个按顺序执行的动作
  ```
  例："先打开门，然后进入房间"
  生成LTL：F(open(door) ∧ F(enter(room)))
  ```

- **条件任务**：基于条件执行的动作
  ```
  例："如果看到红灯，就停止前进"
  生成LTL：G(see(red_light) → X(stop()))
  ```

- **并行任务**：同时执行的动作
  ```
  例："同时打开窗户和关闭门"
  生成LTL：F(open(window) ∧ close(door))
  ```

### 2. 时间操作符

- **最终(Eventually)**："最终到达目的地"
- **总是(Always)**："总是保持安全"
- **暂时(Temporarily)**："暂时停止"
- **立即(Immediate)**："立即执行"

## 四、扩展和自定义

### 1. 添加新的动作词和对象

可以修改`nlp_parser.py`中的`_init_action_verbs`和`_init_objects`方法，添加特定领域的动作词和对象：

```python
# 在nlp_parser.py中添加新的动作词
self.action_verbs['特定领域动作'] = ['动作1', '动作2', '动作3']

# 添加新的对象
self.object_categories['特定领域对象'] = ['对象1', '对象2', '对象3']
```

### 2. 修改LTL生成规则

可以修改`ltl_generator.py`中的生成规则，调整LTL公式的生成方式：

```python
# 在ltl_generator.py中修改特定结构的LTL生成
self.structure_templates['顺序任务'] = "F({first} ∧ F({rest}))"
```

## 五、故障排除

### 1. 常见错误和解决方案

- **模块导入错误**
  - 检查Python版本是否≥3.6
  - 确认模块路径正确
  - 确保所有必要文件都已复制

- **解析失败错误**
  - 检查自然语言描述是否符合支持的模式
  - 确认是否包含了识别的动作词和对象
  - 对于复杂描述，尝试简化为更明确的表达

- **LTL公式验证失败**
  - 检查生成的公式语法是否正确
  - 调整`ltl_validator.py`中的验证规则

### 2. 调试技巧

- 打印语义解析结果，检查提取的动作、对象和结构是否正确
- 使用示例程序测试特定的自然语言描述
- 调整正则表达式模式以提高解析准确率

## 六、性能优化建议

1. **缓存解析结果**：对于重复的自然语言描述，可以缓存解析结果避免重复计算
2. **批量处理**：对于多个目标，可以批量处理以提高效率
3. **异步处理**：在实时应用中，可以使用异步方式处理目标解析

## 七、与项目其他组件的集成

### 与规划器的集成

```python
# 在项目的规划器模块中集成目标解释器
from goal_interpretation import GoalInterpreter
from your_planner_module import Planner

class IntegratedSystem:
    def __init__(self):
        self.goal_interpreter = GoalInterpreter()
        self.planner = Planner()
    
    def execute_natural_language_task(self, natural_language):
        # 1. 解析自然语言为LTL
        ltl_formula = self.goal_interpreter.interpret(natural_language)
        
        # 2. 使用规划器生成计划
        plan = self.planner.generate_plan(ltl_formula.formula)
        
        # 3. 执行计划
        return self.execute_plan(plan)
```

### 与感知系统的集成

```python
# 将感知信息与目标解释结合
from goal_interpretation import GoalInterpreter
from your_perception_module import PerceptionSystem

class PerceptionGoalSystem:
    def __init__(self):
        self.goal_interpreter = GoalInterpreter()
        self.perception = PerceptionSystem()
    
    def process_goal_with_perception(self, natural_language):
        # 获取当前环境感知信息
        perception_data = self.perception.get_current_state()
        
        # 根据感知信息调整自然语言解释
        # ...
        
        # 解析调整后的自然语言
        ltl_formula = self.goal_interpreter.interpret(natural_language)
        
        return ltl_formula
```

## 八、使用限制

- 本模块主要针对中文自然语言进行优化
- 对于过于复杂或模糊的描述可能无法准确解析
- LTL公式的复杂度受限于公式验证器的能力
- 在特殊领域使用时，建议扩展动作词和对象词库

---

通过本指南，您可以将目标解释模块成功集成到embodied-agent-interface项目中，实现自然语言到LTL公式的转换，为智能体提供更直观、灵活的任务描述方式。如有任何问题，请参考示例代码或README.md文档获取更多信息。