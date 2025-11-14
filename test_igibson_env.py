#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
iGibson环境测试与故障排查脚本
将此脚本复制到: /home/yeah/embodied-agent-interface/
在Ubuntu终端中运行: python test_igibson_env.py
"""

import os
import sys
import traceback

# 打印分隔线函数
def print_separator(title):
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")

# 1. 首先导入Gym兼容性模块
print_separator("测试Gym兼容性模块导入")
sys.path.append('/home/yeah/embodied-agent-interface/compat')
try:
    import gym_compat
    print('✅ 已成功加载Gym兼容性模块')
except ImportError as e:
    print(f'⚠️  无法导入Gym兼容性模块: {e}')
    print('建议: 创建compat目录并添加gym_compat.py文件')

# 2. 检查环境变量设置
print_separator("检查环境变量设置")
env_vars = {
    "IGIBSON_ASSETS_PATH": "未设置",
    "IGIBSON_DATASET_PATH": "未设置",
    "IGIBSON_KEY_PATH": "未设置"
}

for var in env_vars:
    env_vars[var] = os.environ.get(var, "未设置")
    print(f"{var}: {env_vars[var]}")

# 3. 检查Rs目录内容
print_separator("检查Rs目录内容")
# 尝试多个可能的Rs目录路径
rs_paths = [
    '/home/yeah/embodied-agent-interface/iGibson/igibson/data/Rs',
    '/home/yeah/embodied-agent-interface/iGibson/assets/dataset/Rs',
    os.environ.get('IGIBSON_DATASET_PATH', '') + '/Rs'
]

found_rs = False
current_rs_path = None

for path in rs_paths:
    if os.path.exists(path):
        found_rs = True
        current_rs_path = path
        print(f'✅ 找到Rs目录: {path}')
        try:
            print('Rs目录内容:', os.listdir(path))
        except Exception as e:
            print(f'⚠️  无法读取Rs目录内容: {e}')
        break

if not found_rs:
    print('❌ 未找到Rs目录，请确保数据集已正确下载')
    print('检查可能的数据集路径:')
    datasets_base_paths = [
        '/home/yeah/embodied-agent-interface/iGibson/igibson/data',
        '/home/yeah/embodied-agent-interface/iGibson/assets/dataset',
        os.environ.get('IGIBSON_DATASET_PATH', '')
    ]
    
    for base_path in datasets_base_paths:
        if os.path.exists(base_path) and os.path.isdir(base_path):
            print(f'在 {base_path} 中找到:')
            try:
                for item in os.listdir(base_path):
                    print(f"  - {item}")
            except Exception as e:
                print(f"  无法读取: {e}")

# 4. 尝试简单导入测试
print_separator("测试iGibson模块导入和渲染器")
try:
    import igibson
    print(f'✅ iGibson版本: {igibson.__version__}')
    
    # 测试渲染器
    try:
        from igibson.render.mesh_renderer.mesh_renderer_cpu import MeshRenderer
        print('✅ 渲染器模块导入成功')
        
        # 尝试加载一些基本模型（如果可用）
        if found_rs:
            print('\n尝试测试渲染器初始化...')
            try:
                # 简单测试场景加载
                print('渲染器初始化...')
                renderer = MeshRenderer(width=256, height=256)
                print('✅ 渲染器创建成功')
                
                # 尝试加载场景文件（如果找到）
                obj_files = [f for f in os.listdir(current_rs_path) 
                           if f.endswith('.obj') or f.endswith('.ply')]
                if obj_files:
                    obj_path = os.path.join(current_rs_path, obj_files[0])
                    print(f'找到模型文件: {obj_path}')
                    print('提示: 完整加载需要更多配置，这里仅确认文件存在')
                else:
                    print('⚠️  在Rs目录中未找到.obj或.ply文件')
                
                renderer.release()
                print('✅ 渲染器释放成功')
            except Exception as e:
                print(f'❌ 渲染器测试失败: {e}')
                traceback.print_exc()
    except ImportError as e:
        print(f'❌ 渲染器模块导入失败: {e}')
except Exception as e:
    print(f'❌ iGibson基本导入失败: {e}')
    traceback.print_exc()

# 5. 检查配置文件路径
print_separator("检查配置文件路径")
config_paths = [
    '/home/yeah/embodied-agent-interface/iGibson/igibson/data/configs',
    '/home/yeah/embodied-agent-interface/iGibson/configs',
    os.path.join(os.environ.get('IGIBSON_ASSETS_PATH', ''), 'configs')
]

found_config = False
for config_path in config_paths:
    if os.path.exists(config_path) and os.path.isdir(config_path):
        found_config = True
        print(f'✅ 找到配置文件目录: {config_path}')
        try:
            config_files = [f for f in os.listdir(config_path) if f.endswith('.yaml')]
            print(f'找到 {len(config_files)} 个配置文件:')
            for i, config_file in enumerate(config_files[:5]):
                print(f"  - {config_file}")
            if len(config_files) > 5:
                print(f"  ... 等 {len(config_files) - 5} 个文件")
        except Exception as e:
            print(f'⚠️  无法读取配置文件目录: {e}')
        break

if not found_config:
    print('❌ 未找到配置文件目录')
    
print_separator("测试完成")
print("请将以上输出信息用于故障排查。")
print("下一步: 运行 test_igibson_minimal.py 进行最小化测试")