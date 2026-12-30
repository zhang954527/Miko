<div align="center">
  <img src="../static/logo-mochi.png" alt="Miko" width="92" />
  <h1>Miko</h1>
  <p><strong>从此告别干等 AI Agent —— 一个统一驱动 Antigravity、Codex 与 Claude Code 的个人全能助手：实时对话、后台并行任务、手机随时掌控。</strong></p>
  <p>
    <a href="../README.md">English</a> ·
    <strong>简体中文</strong> ·
    <a href="README.ja.md">日本語</a> ·
    <a href="README.ko.md">한국어</a> ·
    <a href="../worker/README.md">Worker 节点文档</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.9+-3776ab?logo=python&logoColor=white" alt="Python 3.9+" />
    <img src="https://img.shields.io/badge/License-MIT-22c55e" alt="MIT License" />
    <img src="https://img.shields.io/badge/界面语言-支持_8_种语言-6366f1" alt="支持 8 种语言" />
    <img src="https://img.shields.io/badge/Local--First-SQLite%20%2B%20零遥测-0ea5e9" alt="本地优先" />
  </p>
</div>

---

## 界面预览

<p align="center">
  <img src="assets/zh-CN/miko-hero-desktop.png" alt="Miko 桌面浅色主题 — 全双工主对话、任务收件箱与主动情报雷达" width="100%" />
  <br />
  <em>桌面端浅色主题 · 全双工极速对话 + 后台任务摘要卡片 + 悬浮收件箱 + 右侧主动情报雷达</em>
</p>

<p align="center">
  <img src="assets/zh-CN/miko-dark-workbench.png" alt="Miko 桌面深色主题 — 原生 CLI 编程会话与右侧分栏文件代码浏览器" width="100%" />
  <br />
  <em>桌面端深色主题 · 原生 CLI 编程会话（自动 Git 分支隔离）+ 右侧多标签文件树与代码预览工作台</em>
</p>

<p align="center">
  <img src="assets/zh-CN/miko-mobile-pwa.png" alt="Miko 手机端 PWA — 深色对话流与米黄主题多 CLI 会话抽屉" width="100%" />
  <br />
  <em>手机端 60fps PWA · 深色全双工主对话 + 米黄主题多 CLI 会话侧滑抽屉</em>
</p>

---

## 核心架构：全双工双循环与五路智能分流

大多数 AI 工具在你发完一句话后就会**卡住输入框让你干等**。**Miko 将「极速实时对话」与「深度异步执行」彻底解耦，通过全双工双循环架构实现永不阻塞的交互体验：**

<p align="center">
  <img src="assets/zh-CN/miko-dual-loop-architecture.svg" alt="Miko 全双工双循环架构原理图" width="100%" />
</p>

### 实时对话与分流机制

1. **循环一 · System-1 极速前台（首字 `< 1s`，零工具阻塞）**
   - 毫秒级读取内存 `<dot_world_state>` 全局快照（运行中的后台任务、近期完成摘要、置顶会话、在线 Worker CLI 与共享记忆索引），**本轮严禁调用任何耗时工具**。
   - 立刻向界面流式输出自然回复（还原真实 IM 节奏：`已发送 → 已读 → 思考中 → 顺滑流式输出`），输入框始终可用，随时插话、追问或切话题。
2. **五路确定性意图分流（`<dot_action>` 路由指令）**
   - **`direct_reply`（直接秒回）** — 闲聊、知识问答、查后台进度等无需外部工具的问题，在循环一直接完整答复。
   - **`spawn_bg_job`（隐形后台快查）** — 查天气、查日历、拉取简要外部状态等轻量只读查询，转交隐形后台任务执行，跑完直接把精炼结果卡推回主对话。
   - **`dispatch_session`（新建隔离会话）** — 读代码、改 Bug、架构设计或深度调研，自动新建可见子 Session、**按需自动创建独立 Git Worktree 分支**并同步统一 TODO，且**原样透传你的原始输入与图片**（绝不经模型改写）。
   - **`continue_session`（续跑已有会话）** — 识别你提到的已有/置顶会话，直接续用原会话上下文、工作目录与 Worktree，避免重复开新坑。
   - **`steer / cancel`（中途纠偏与取消）** — 任务运行途中随时补充条件、插话纠偏或一键中止。
3. **循环二 · System-2 异步执行面与实时回传总线**
   - 统一并发调度（最高 24 路并发）运行在 **LocalWorker** 与远端 **Worker 节点**（`pa_worker.py`）上的原生官方 CLI。
   - 任务完成后通过 WebSocket + SQLite WAL 回传总线推送精炼结果卡、更新悬浮 **后台任务收件箱**（跨设备实时同步已读/未读状态，支持一键升格为独立会话与多标签精读），并同步刷新 System-1 全局状态。

---

## 核心优势

- **即时对话，无需等待** — 任何时候都能直接跟 Miko 说话，绝不卡死输入框。后台自动分流派发任务、并行跟踪执行、完成后自动汇总回传，不打断思路。
- **笃信原生 Harness 的最佳匹配性：不自造 Harness、不加注入、以 CLI 形式直接接入** — 我们相信每个前沿模型与其官方联合训练的原生 Harness 才具备最优匹配度。Miko 刻意**不重新造一层 Agent Harness，也不做侵入式 Prompt / 工具注入**，而是直接以原生 CLI 形式接入（**Claude Code**、**OpenAI Codex**、**Antigravity / Gemini** 及自定义代理端点），100% 保留原生工具链、推理表现、MCP、Hooks、Skills、权限策略以及**与终端的双向历史同步**。
- **UI 设计简洁明了、易用快捷，动画效果流畅** — 极简克制的现代界面与低负担直觉操作（一键收缩专注会话栏、悬浮收件箱防刷屏、手机左边缘右滑手势抽屉、暗黑 / 浅白 / 米黄三套精致主题），搭配 60fps 细腻丝滑的微动效（平滑流式输出、已发送/已读双勾编排、收件箱退场动画、锚点锁定无跳动历史加载），电脑与手机端都同样轻快顺手。
- **内置 8 种界面语言实时切换** — 原生完整支持 **8 种语言**：**简体中文、English、日本語、한국어、Français、Português、Español、Deutsch**，侧边栏与设置页一键零刷新切换。
- **订阅跟踪，主动推送** — 订阅 arXiv 论文、GitHub 开源仓库、Hacker News 或开放问题；Miko 定时深读原文与源码，把核心结论压缩成 3 句话主动推送到主对话流。
- **真正的个人全能 Agent** — 不只是写代码工具：编程开发、自动 Git Worktree 隔离、行级 Diff 审查、工单双向联动、统一 TODO、论文调研、跨设备协作（Linux 服务器 + MacBook + GPU 机）与手机端 PWA 全部合一。
- **统一长期记忆（Compiled Wiki）** — 内置跨 CLI 共享记忆库，通过 `SessionStart` Hook 与定时编纂（Curator）自动沉淀你的偏好与决策；从 Claude 切到 Codex 或 Antigravity 也能无缝延续上下文。
- **本地部署，隐私安全** — 完全自托管在你的本机或私有服务器，本地 SQLite WAL 存储、PBKDF2 + `HttpOnly` 鉴权、远端 Worker 仅主动出站 WebSocket 连接并带本地命令白名单与审计日志，零遥测、零云端锁定。
- **高颜值 CLI 图标定制** — 官方 CLI 自动显示高清官方矢量标，非官方/代理 CLI 自动切换宝石蓝定制标，支持为每个 CLI 上传自定义图片与一键换单色。

---

## 部署架构：单 Hub 控制面 + 统一 Worker 执行面

- **Hub（控制面）** 运行在一台常驻机器上，负责状态存储、鉴权、双循环调度、记忆、雷达，并**直接向浏览器提供 Web / PWA 前端**。
- **Worker（执行面）** 负责一切 CLI 执行、文件与命令操作。Hub 所在机器默认内置同进程 **`LocalWorker`**（可用 `--no-local-worker` 关闭，把 Hub 变成纯云端轻量控制面），与 MacBook / GPU 机上的远端 `pa_worker.py` 完全平权。

---

## 快速开始

### 方式一：让 AI Agent 一键自动安装部署到可用（推荐）

如果你本机已经装了 **Claude Code**、**Codex** 或 **Antigravity**，直接复制下面这一行命令到终端运行（可把开头的 `claude` 替换成 `codex` 或 `agy`），Agent 会自动完成拉代码、建环境、装依赖、启动服务、排错并验证可访问：

```bash
claude "帮我把 https://github.com/zhang954527/Miko.git 克隆到 ~/Miko，创建 Python 3.10+ 虚拟环境 (.venv) 并安装 requirements.txt，自动检测本机可用的 CLI（claude、codex、agy 等），在后台启动 Miko Hub（默认 127.0.0.1:14500，如端口被占用自动换端口，并视系统按需配置 systemd/LaunchAgent 常驻），验证首页返回 HTTP 200；遇到任何依赖或环境问题自动排查修复，直到彻底跑通后把可直接打开的访问地址和检测到的 CLI 列表发给我。"
```

也可以把下面这段提示词直接粘贴给任意编程 Agent（Cursor、Windsurf 等）：

```text
帮我在本机安装并部署 Miko（https://github.com/zhang954527/Miko.git），直到完全可用：
1. 克隆仓库到 ~/Miko（若已存在则更新）。
2. 创建 Python 3.10+ 虚拟环境（.venv）并安装 requirements.txt。
3. 检测本机已安装的编程 CLI（claude、codex、agy 等）并汇报状态。
4. 后台启动 Miko Hub（默认 127.0.0.1:14500，端口冲突自动换口）并验证 HTTP 200 可访问。
5. 如遇到环境或依赖报错请自动排查修复，最终给我可直接打开的浏览器地址。
```

### 方式二：手动安装启动

```bash
git clone https://github.com/zhang954527/Miko.git
cd Miko
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 启动 Hub（默认监听 http://127.0.0.1:14500）
python3 -m miko
```

浏览器打开 `http://127.0.0.1:14500`，首次访问会直接弹出**初始化口令页面**，设置完成即可进入工作台（也可在终端执行 `./bin/pa-ctl passwd`）。

> **纯云端 / 无本地 CLI 模式**：`python3 -m miko --host 0.0.0.0 --port 14500 --no-local-worker`

若需接入 MacBook 或其他机器作为远端 Worker 节点，详见 [worker/README.md](../worker/README.md)。

---

## 目录结构

```text
Miko/
├── miko/                 # 核心后端 Python 包（双循环前台、编排器、SQLite 存储、Worker Hub）
├── static/               # 零构建 Web / PWA 前端（60fps 动效、8 种语言、3 套主题）
├── worker/               # 零依赖远端 Worker 节点（pa_worker.py）与部署说明
├── bin/                  # 本地控制 CLI（pa-ctl）与共享记忆 Hook
├── docs/                 # 多语言文档、架构原理图与界面预览截图
├── tests/                # 自动化测试套件
├── Dockerfile            # 云端 / 无本地 CLI Hub 容器构建文件
├── docker-compose.yml    # 一键容器编排配置
├── pyproject.toml        # Python 打包配置与 miko-hub 入口
└── server.py             # 兼容启动入口（支持 python3 -m miko 或 python3 server.py）
```

---

## 参考与致谢

- 本项目在个人 Agent 交互理念与设计上参考并致谢了 [nwverse/persona](https://github.com/nwverse/persona) 项目。

---

## 开源协议

[MIT License](../LICENSE)
