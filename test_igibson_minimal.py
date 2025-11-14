#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
iGibson最小化测试脚本 - 兼容版
将此脚本复制到: /home/yeah/embodied-agent-interface/
在Ubuntu终端中运行: python test_igibson_minimal.py
"""

import sys
import os
import traceback
import subprocess
import importlib.util

def print_separator(title):
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")

def check_glsl_version():
    """检查系统GLSL版本支持情况"""
    print_separator("检查GLSL版本兼容性")
    try:
        # 尝试运行glxinfo命令检查OpenGL/GLSL版本
        result = subprocess.run(['glxinfo', '-v'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # 解析输出查找GLSL版本信息
        glsl_version_found = False
        supported_versions = []
        
        for line in result.stdout.split('\n'):
            if 'GLSL version' in line or 'shading language' in line.lower():
                print(f"{line.strip()}")
                glsl_version_found = True
                
                # 提取支持的版本信息
                if 'Supported versions' in line:
                    supported_versions.append(line.split(':')[1].strip())
        
        if not glsl_version_found:
            print("⚠️  无法通过glxinfo检测GLSL版本")
            print("   系统可能不支持glxinfo命令或未安装mesa-utils")
        
        # 检查是否支持GLSL 4.60
        if any('4.6' in ver for ver in supported_versions) or '4.6' in result.stdout:
            print("✅ 系统支持GLSL 4.60")
        else:
            print("❌ 系统不支持GLSL 4.60")
            print("   iGibson渲染器需要GLSL 4.60，建议使用兼容模式或CPU渲染")
            
    except FileNotFoundError:
        print("⚠️  glxinfo命令不可用，请安装mesa-utils: sudo apt install mesa-utils")
    except Exception as e:
        print(f"⚠️  检测GLSL版本时出错: {e}")
        
    # 返回建议
    print("\n兼容性建议:")
    print("1. 使用CPU渲染模式 (use_gpu: false)")
    print("2. 禁用高级渲染功能")
    print("3. 使用无头模式运行")
    print("4. 考虑更新显卡驱动或使用支持GLSL 4.60的GPU")

def setup_gym_compatibility():
    """内置Gym兼容性支持，不依赖外部模块"""
    print_separator("设置Gym兼容性")
    try:
        # 内置Gym兼容性设置
        if 'gym' not in sys.modules:
            # 尝试导入gymnasium作为gym
            try:
                import gymnasium as gym
                sys.modules['gym'] = gym
                print("✅ 成功将gymnasium作为gym导入")
                print(f"   - 版本: {gym.__version__}")
                return True
            except ImportError:
                # 尝试导入原始gym
                try:
                    import gym
                    print(f"⚠️  导入了原始gym版本: {gym.__version__}")
                    print("   注意: 原始gym已停止维护，建议安装gymnasium")
                    print("   命令: pip install gymnasium")
                    return True
                except ImportError:
                    print("❌ 无法导入gym或gymnasium")
                    print("   建议安装: pip install gymnasium")
                    return False
        else:
            print("⚠️  gym模块已经存在于sys.modules中")
            return True
    except Exception as e:
        print(f"❌ Gym兼容性设置失败: {e}")
        traceback.print_exc()
        return False

def test_igibson_import():
    """测试iGibson模块导入"""
    print_separator("测试iGibson模块导入")
    try:
        import igibson
        print(f'✅ iGibson版本: {igibson.__version__}')
        
        # 检查iGibson根目录
        try:
            from igibson.utils.utils import get_igibson_root
            root_path = get_igibson_root()
            print(f'✅ iGibson根路径: {root_path}')
        except Exception as e:
            # 备选方法获取根目录
            igibson_root = os.path.dirname(igibson.__file__)
            print(f'⚠️ 使用备选方法获取根目录: {e}')
            print(f'✅ iGibson根目录: {igibson_root}')
            root_path = igibson_root
        
        # 检查关键子目录
        key_dirs = {
            'data': os.path.join(root_path, 'data'),
            'envs': os.path.join(root_path, 'envs'),
            'render': os.path.join(root_path, 'render'),
            'scenes': os.path.join(root_path, 'scenes'),
            'utils': os.path.join(root_path, 'utils')
        }
        
        for dir_name, dir_path in key_dirs.items():
            if os.path.exists(dir_path) and os.path.isdir(dir_path):
                print(f"✅ 找到{dir_name}目录: {dir_path}")
            else:
                print(f"⚠️  {dir_name}目录不存在: {dir_path}")
        
        # 检查是否能访问数据目录
        data_dir = os.path.join(root_path, 'data')
        if os.path.exists(data_dir):
            print(f'✅ 数据目录内容:')
            try:
                for item in os.listdir(data_dir):
                    print(f"  - {item}")
                # 检查Rs目录
                rs_dir = os.path.join(data_dir, 'Rs')
                if os.path.exists(rs_dir) and os.path.isdir(rs_dir):
                    print(f'✅ 找到Rs目录: {rs_dir}')
                    rs_contents = os.listdir(rs_dir)
                    print(f'   Rs目录包含 {len(rs_contents)} 个文件/目录')
            except Exception as e:
                print(f"⚠️  读取数据目录内容时出错: {e}")
        
        return True
    except Exception as e:
        print(f"❌ iGibson导入失败: {e}")
        traceback.print_exc()
        return False

def test_core_modules():
    """安全测试核心模块导入，避免触发GLSL错误"""
    print_separator("测试核心模块导入（安全模式）")
    
    # 根据实际运行结果，移除对igibson.core模块的测试
    modules = {
        'igibson.envs': '环境模块',
        'igibson.utils': '工具模块',
        'igibson.scenes': '场景模块'
    }
    
    # 渲染模块单独测试，避免触发GLSL错误
    render_module = 'igibson.render'
    
    all_imports_ok = True
    
    # 测试非渲染模块
    for module_name, description in modules.items():
        try:
            importlib.import_module(module_name)
            print(f"✅ {description}: {module_name}")
        except ImportError as e:
            print(f"❌ {description} ({module_name}) 导入失败: {e}")
            all_imports_ok = False
        except Exception as e:
            print(f"❌ {description} ({module_name}) 测试出错: {e}")
            all_imports_ok = False
    
    # 安全测试渲染模块 - 仅导入模块，不初始化渲染器
    print(f"\n⚠️  安全测试{render_module}模块（不初始化渲染器）")
    try:
        importlib.import_module(render_module)
        print(f"✅ 渲染模块导入成功: {render_module}")
        print("   注意: 由于GLSL兼容性问题，未测试渲染器初始化")
    except ImportError as e:
        print(f"❌ 渲染模块导入失败: {e}")
        all_imports_ok = False
    except Exception as e:
        print(f"❌ 渲染模块测试出错: {e}")
        all_imports_ok = False
    
    return all_imports_ok

def test_dependencies():
    """测试关键依赖项"""
    print_separator("测试关键依赖项")
    
    dependencies = {
        'numpy': '数值计算库',
        'pybullet': '物理引擎',
        'trimesh': '3D模型处理',
        'Pillow': '图像处理',
        'matplotlib': '绘图库',
        'scipy': '科学计算库'
    }
    
    all_deps_ok = True
    
    for dep_name, description in dependencies.items():
        try:
            module = importlib.import_module(dep_name)
            # 获取版本号
            version = getattr(module, '__version__', '未知版本')
            print(f"✅ {description}: {dep_name} ({version})")
        except ImportError:
            print(f"⚠️  {description} ({dep_name}) 未安装")
            all_deps_ok = False
        except Exception as e:
            print(f"❌ {description} ({dep_name}) 测试出错: {e}")
            all_deps_ok = False
    
    # 特别检查NumPy版本，因为有兼容性警告
    try:
        import numpy as np
        if np.__version__.startswith('2.'):
            print("⚠️  注意: NumPy 2.0+可能与某些旧版库存在兼容性问题")
            print("   如果遇到问题，可尝试: pip install numpy==1.26.4")
    except:
        pass
    
    # 根据测试结果添加Pillow安装提示
    if 'Pillow' not in [m for m in sys.modules.keys() if 'PIL' in m]:
        print("\n📋 建议安装缺失的依赖:")
        print("   pip install Pillow")
        print("   这可能是渲染和图像处理功能所必需的")
    
    return all_deps_ok

def create_basic_config_example():
    """创建一个简单的配置示例文件"""
    print_separator("创建配置示例")
    
    config_path = '/home/yeah/embodied-agent-interface/basic_config.yaml'
    
    try:
        config_content = '''# 基础iGibson配置 - 兼容版
# 专为不支持GLSL 4.60的环境设计

# 核心设置 - 避免渲染问题
simulation_mode: 'headless'  # 使用无头模式
use_gpu: false               # 使用CPU渲染

# 场景和环境
scene_id: 'empty'            # 使用空场景
enable_physics: true

# 传感器配置
sensor_width: 128
sensor_height: 128
vertical_fov: 90
output: ['nonviz_sensor']    # 避免可视化传感器

# 机器人和任务
task_type: 'idle'            # 简单任务类型

# 兼容性设置
enable_shadow: false         # 禁用阴影
use_simple_skybox: true      # 使用简单天空盒
'''
        
        with open(config_path, 'w') as f:
            f.write(config_content)
        
        print(f"✅ 创建了基础配置文件: {config_path}")
        print("   此配置专为不支持GLSL 4.60的环境设计")
        return True
    except Exception as e:
        print(f"❌ 创建配置文件失败: {e}")
        return False

def main():
    """主测试函数"""
    print("开始iGibson最小化测试（兼容版）...")
    print(f"Python版本: {sys.version}")
    
    # 按顺序运行测试
    tests = [
        check_glsl_version,
        setup_gym_compatibility,
        test_igibson_import,
        test_core_modules,
        test_dependencies,
        create_basic_config_example
    ]
    
    all_tests_passed = True
    for test_func in tests:
        try:
            if not test_func():
                all_tests_passed = False
        except Exception as e:
            print(f"❌ 测试函数 {test_func.__name__} 运行时出错: {e}")
            traceback.print_exc()
            all_tests_passed = False
    
    print_separator("测试总结")
    if all_tests_passed:
        print("✅ 所有测试项目已完成！")
    else:
        print("❌ 部分测试项目失败，请查看上面的错误信息")
    
    print("\n针对GLSL兼容性问题的关键建议:")
    print("1. 使用CPU渲染模式 (use_gpu: false)")
    print("2. 运行提供的简单测试脚本: python test_simple_env.py")
    print("3. 使用创建的基础配置文件: basic_config.yaml")
    print("4. 避免初始化渲染器，使用非可视化模式")
    print("5. 考虑更新系统OpenGL驱动以支持GLSL 4.60")
    
    print("\n下一步:")
    print("1. 运行: python test_simple_env.py  # 简单环境测试，不初始化渲染器")
    print("2. 参考生成的配置文件进行自定义")
    print("3. 如需渲染功能，请考虑更新OpenGL驱动或使用支持GLSL 4.60的GPU")

if __name__ == "__main__":
    main()