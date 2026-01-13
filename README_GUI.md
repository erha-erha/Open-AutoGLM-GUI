# Open-AutoGLM GUI 版

> 🤖 **本项目由 [Kilo Code](https://kilocode.ai) 使用 Claude Opus 4 模型自动修改和增强**
> 
> 📦 **原项目**: [zai-org/Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM)

---

## 📖 项目简介

Open-AutoGLM GUI 是基于 [Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM) 开发的图形化界面版本，让您可以通过自然语言控制您的 Android 手机，无需命令行操作。

### ✨ 新增功能

- 🖥️ **图形化界面** - 简洁美观的 Apple 风格 GUI
- 🚀 **一键部署** - 自动安装 ADB Keyboard 输入法
- ⚙️ **可视化配置** - 支持 API Key、API 地址、模型名称配置
- 📱 **设备状态监控** - 实时显示手机连接状态
- 📋 **执行日志** - 实时查看任务执行过程
- 🎯 **快捷任务** - 预设常用任务一键执行

---

## 🔧 安装要求

### 系统要求
- Windows 10/11 64位
- Android 手机（开启 USB 调试）
- USB 数据线（支持数据传输）

### 软件依赖
- ADB (Android Debug Bridge)
- Python 3.10+ (源码运行时需要)

---

## 🚀 快速开始

### 方式一：直接运行程序（推荐）

1. 下载 `dist/Open-AutoGLM-GUI.exe`
2. 确保 ADB 已安装并添加到系统 PATH
3. 双击运行 `Open-AutoGLM-GUI.exe`

### 方式二：运行源码

1. 安装依赖：
```bash
pip install -r requirements.txt
pip install -e .
```

2. 运行 GUI：
```bash
python gui_app.py
```

或者双击 `启动界面.bat`

---

## 📱 手机配置

首次使用前，请确保完成以下配置：

### 1. 开启 USB 调试
- 设置 → 关于手机 → 连续点击「版本号」7次（开启开发者选项）
- 设置 → 开发者选项 → 开启「USB 调试」

### 2. 设置手势导航（重要）
- 设置 → 系统 → 导航方式 → 手势导航
- ⚠️ 部分功能需要手势导航才能正常工作

### 3. 连接手机
- 使用支持数据传输的数据线连接电脑
- 手机弹出 USB 调试授权提示时，点击「允许」

### 4. 安装 ADB Keyboard
- 在 GUI 中点击「🚀 一键部署」按钮
- 自动下载安装 ADB Keyboard 输入法

---

## ⚙️ API 配置

点击 GUI 右上角的「⚙️ 设置」按钮可配置：

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| API Key | 智谱 AI API 密钥 | 已内置测试密钥 |
| API 地址 | API 服务端点 | https://open.bigmodel.cn/api/paas/v4 |
| 模型名称 | 使用的模型 | autoglm-phone |

### 获取 API Key
1. 访问 [智谱 AI 开放平台](https://open.bigmodel.cn)
2. 注册并创建 API Key
3. 在设置中填入您的 API Key

---

## 📋 使用示例

在输入框中输入自然语言任务，点击「▶️ 执行任务」：

- 「打开微信发送消息给张三」
- 「打开淘宝搜索耳机」
- 「打开美团搜索火锅」
- 「打开抖音刷视频」
- 「打开设置查看电池电量」

---

## 📁 项目结构

```
Open-AutoGLM/
├── gui_app.py          # GUI 应用主程序
├── main.py             # 核心命令行程序
├── config.json         # 配置文件（自动生成）
├── 启动界面.bat         # GUI 启动脚本
├── 启动AutoGLM.bat      # 命令行启动脚本
├── ADBKeyboard.apk     # ADB 输入法安装包
├── requirements.txt    # Python 依赖
├── dist/               # 打包后的可执行文件
│   └── Open-AutoGLM-GUI.exe
├── phone_agent/        # 核心模块
└── resources/          # 资源文件
```

---

## 🛠️ 开发信息

### 技术栈
- Python 3.10+
- Tkinter (GUI)
- PyInstaller (打包)
- ADB (设备控制)
- 智谱 BigModel API

### 修改说明
本项目在原版 Open-AutoGLM 基础上新增：
- `gui_app.py` - 完整的图形化界面
- `启动界面.bat` - 快捷启动脚本
- 自动化手机环境部署功能
- API 配置持久化存储

---

## 🙏 致谢

- **原项目**: [zai-org/Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM)
- **AI 开发**: 本 GUI 版本由 [Kilo Code](https://kilocode.ai) 使用 Claude Opus 4 模型自动生成
- **模型服务**: [智谱 AI](https://open.bigmodel.cn)

---

## 📄 许可证

本项目遵循原项目的开源许可证。请查阅原项目获取详细信息。

---

## ⚠️ 免责声明

- 本工具仅供学习和研究使用
- 请勿用于任何违反法律法规或平台规定的用途
- 使用本工具产生的任何后果由用户自行承担