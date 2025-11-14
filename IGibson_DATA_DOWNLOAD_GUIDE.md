# iGibson 数据下载与本地部署指南

本文件说明如何手动下载 iGibson 所需的资源（assets、dataset、key），以及如何把它们放到仓库中让 iGibson 直接使用。文档同时提供快速 smoke test 验证和可选方案（先不下载全部大数据、先做项目中其他模块优化）。

重要原则
- 我们不会对原远端 git 仓库做任何操作（不运行 `git pull` / `git lfs pull` / push 等）。
- 只在本地放置下载的 tar 包并解压到指定目录，使 iGibson 在本地可用。
- 若网络/带宽受限，可先只下载 demo 场景以做功能验证，或先推进项目的其它模块开发。

环境前提（已在 conda 环境 `eai-eval` 中验证）
- iGibson 的默认数据路径（在本仓库内）为：
  - assets 目录：/home/yeah/embodied-agent-interface/iGibson/igibson/data/assets
  - ig_dataset：/home/yeah/embodied-agent-interface/iGibson/igibson/data/ig_dataset
  - igibson.key：/home/yeah/embodied-agent-interface/iGibson/igibson/data/igibson.key

主要下载文件（优先顺序）
1. assets（大）
   - URL: https://storage.googleapis.com/gibson_scenes/assets_igibson.tar.gz
   - 用途：纹理、模型、材质等渲染资源。
2. ig_dataset（大）
   - URL: https://storage.googleapis.com/gibson_scenes/ig_dataset.tar.gz
   - 用途：场景与对象数据（interactive scenes）
3. igibson.key（小）
   - URL: https://storage.googleapis.com/gibson_scenes/igibson.key
   - 用途：数据访问验证/许可文件

可选（按需）
- Demo 场景（快速验证）
  - Rs demo: https://storage.googleapis.com/gibson_scenes/Rs.tar.gz
- 额外场景/材料
  - default_materials.tar.gz: https://storage.googleapis.com/gibson_scenes/default_materials.tar.gz
  - threedfront_urdfs.tar.gz: https://storage.googleapis.com/gibson_scenes/threedfront_urdfs.tar.gz

手动下载与放置步骤（推荐使用 wget，支持断点续传）：

1) 创建目标目录（若尚未存在）：

```bash
mkdir -p /home/yeah/embodied-agent-interface/iGibson/igibson/data
mkdir -p /home/yeah/embodied-agent-interface/iGibson/igibson/data/ig_dataset
```

2) 下载并解压 assets：

```bash
# 下载到 /tmp，支持断点续传
wget -c -O /tmp/assets_igibson.tar.gz "https://storage.googleapis.com/gibson_scenes/assets_igibson.tar.gz"
# （可选）查看包内结构确认
tar -tzf /tmp/assets_igibson.tar.gz | head -n 50
# 解包到 data 的父目录（会生成或填充 data/assets）
tar -zxf /tmp/assets_igibson.tar.gz --directory /home/yeah/embodied-agent-interface/iGibson/igibson/data
# 检查
ls -la /home/yeah/embodied-agent-interface/iGibson/igibson/data | head
```

3) 下载并解压 ig_dataset：

```bash
wget -c -O /tmp/ig_dataset.tar.gz "https://storage.googleapis.com/gibson_scenes/ig_dataset.tar.gz"
# 查看包内，确认
tar -tzf /tmp/ig_dataset.tar.gz | head -n 50
# 将内部内容直接解到 ig_dataset 目录（去掉顶层目录）
tar -zxf /tmp/ig_dataset.tar.gz --strip-components=1 --directory /home/yeah/embodied-agent-interface/iGibson/igibson/data/ig_dataset
# 检查场景目录
ls -la /home/yeah/embodied-agent-interface/iGibson/igibson/data/ig_dataset/scenes | head
```

4) 下载 igibson.key：

```bash
wget -O /home/yeah/embodied-agent-interface/iGibson/igibson/data/igibson.key "https://storage.googleapis.com/gibson_scenes/igibson.key"
ls -la /home/yeah/embodied-agent-interface/iGibson/igibson/data/igibson.key
```

5) （快速验证）只下载 demo 场景（若不想先下全部数据）：

```bash
wget -c -O /tmp/Rs.tar.gz "https://storage.googleapis.com/gibson_scenes/Rs.tar.gz"
# 解压到 igibson.data 根目录（或替换为 igibson.g_dataset_path）
tar -zxf /tmp/Rs.tar.gz --directory /home/yeah/embodied-agent-interface/iGibson/igibson/data
```

完整下载注意事项
- 文件体积大（多 GB），请先确认磁盘空间（建议空闲数十 GB）。
- 若网络受限，优先使用 demo 或把 tar 包在能联网的机器上下载好，再通过外部介质传到运行机。
- wget 的 `-c` 参数允许继续以前中断的下载；重复运行相同 wget 命令即可续传。

完成放置后的本地验收（在 conda 环境 `eai-eval` 中执行）

1) 激活环境并运行 headless smoke test（初始化 Simulator）：

```bash
source /home/yeah/anaconda3/etc/profile.d/conda.sh
conda activate eai-eval
python - <<'PY'
from igibson.simulator import Simulator
try:
    sim = Simulator(mode='headless', use_pb_gui=False)
    print('Simulator initialized. Renderer type:', type(sim.renderer).__name__)
    sim.disconnect()
    print('Simulator disconnected cleanly')
except Exception as e:
    import traceback
    print('Simulator initialization failed:', e)
    traceback.print_exc()
PY
```

2) 若要加载示例场景（示例）：

```python
from igibson.scenes.scene_utils import load_scene_from_path
from igibson.simulator import Simulator
sim = Simulator(mode='headless')
# 这里以 ig_dataset 内的某个 scene 文件夹名替代 '0000'，参见 igibson.ig_dataset_path/scenes
scene_path = '/home/yeah/embodied-agent-interface/iGibson/igibson/data/ig_dataset/scenes/SCENE_NAME'
# 使用仓库的 scene loader（示例性）
# scene = load_scene_from_path(scene_path)
# sim.import_scene(scene)
# sim.disconnect()
```

（注意：具体的场景加载 API 参见 iGibson 文档和 `igibson/scenes` 下的实现。）

当你下载并解压完毕，请回复 “已放好”，我会：
- 在你的 conda env 下运行 headless smoke test（步骤已列出），
- 或根据你给定的具体 scene_name 加载并测试场景渲染与物理同步性能。

建议的项目优先级策略（当数据过大/网络慢时）：
- 优先方案 A（推荐）：先下载小型 demo（Rs）并做 smoke test，验证运行环境（渲染 + pybullet）正常。与此同时团队可以并行优化项目的其他三个模块。
- 方案 B（保守）：在能联网的机器下载完整 tar 包，然后通过外部存储（或内网拷贝）到主机上完成解压；适合受限环境。
- 方案 C（全部延后）：若你决定不下载任何数据，提前把渲染/资源依赖抽象化（例如在代码中提供 mock 数据或开关）也是可行的工程方向，但需要修改项目代码。

如果你希望，我可以：
- 生成一个可运行的 shell 脚本（把上面的 wget+tar 命令包装好）供你在本机运行；或者
- 在你手动完成下载后，远程运行 smoke test 并给出结果/调试建议。

---
文件生成位置：`IGibson_DATA_DOWNLOAD_GUIDE.md`（仓库根目录）。

告诉我你想先要脚本还是你会手动下载；或者直接回复“已放好”让我开始验证。祝下载顺利！
