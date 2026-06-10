# 🔍 CodeGraph-CLI Pro

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Zero%20Dependencies-✓-success?style=flat-square)]()
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey?style=flat-square)]()

**🚀 Lightweight Code Knowledge Graph & Architecture Visualization Engine**

*Zero dependencies · Pure Python · TUI Dashboard · Multi-language support*

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
## 🇺🇸 English

### 🎉 Project Introduction

CodeGraph-CLI Pro is a **lightweight code knowledge graph and architecture visualization engine** designed for developers who need to quickly understand complex codebases. Inspired by the trending [CodeGraph](https://github.com/topics/codegraph) project on GitHub, we built this tool from scratch with a focus on **zero dependencies**, **terminal-native experience**, and **lightning-fast analysis**.

**Core Pain Points Solved:**
- 🕐 Spending hours understanding legacy codebases with poor documentation
- 🔍 Lost in complex function call chains and module dependencies
- 📊 No quick way to assess code complexity and architecture health
- 🤖 AI coding assistants lacking full project context

**Self-Developed Differentiation:**
- ✅ **Zero Dependencies** - Pure Python standard library, no pip install hell
- ✅ **Terminal Native** - Beautiful TUI dashboard directly in your terminal
- ✅ **Multi-Language Support** - Python, JavaScript, TypeScript, Java, Go, Rust, C/C++
- ✅ **AI-Enhanced** - Structured code graph output perfect for LLM context
- ✅ **Lightning Fast** - Analyze 1000+ files in seconds

### ✨ Core Features

| Feature | Description | Emoji |
|---------|-------------|-------|
| **📁 Code Structure Tree** | Hierarchical visualization of modules, classes, and functions | 🌳 |
| **📊 Project Statistics** | LOC, complexity scores, node distributions | 📈 |
| **🔗 Relationship Graph** | Call chains, inheritance, imports, contains | 🕸️ |
| **⚠️ Complexity Warnings** | Highlight high-complexity functions automatically | 🔥 |
| **📤 JSON Export** | Machine-readable output for CI/CD integration | 💾 |
| **🎨 Color Themes** | Auto-detect terminal color support | 🌈 |
| **🔍 File Metrics** | Top files by complexity ranking | 📋 |
| **🚀 Zero Config** | Works out of the box, no setup needed | ✨ |

### 🚀 Quick Start

#### Requirements
- Python 3.8 or higher

#### Installation

```bash
# Install from PyPI (recommended)
pip install codegraph-cli-pro

# Or install from source
git clone https://github.com/gitstq/CodeGraph-CLI-Pro.git
cd CodeGraph-CLI-Pro
pip install -e .
```

#### Usage

```bash
# Analyze current directory
codegraph .

# Analyze specific project
codegraph /path/to/your/project

# Show tree view only
codegraph . --format tree

# Show statistics only
codegraph . --format stats

# Export to JSON
codegraph . --output report.json

# Exclude directories
codegraph . --exclude venv tests node_modules

# Disable colors
codegraph . --no-color
```

### 📖 Detailed Usage Guide

#### Output Formats

| Format | Description | Command |
|--------|-------------|---------|
| `all` | Default: stats + tree + graph | `codegraph .` |
| `tree` | Code structure hierarchy | `codegraph . --format tree` |
| `stats` | Project statistics only | `codegraph . --format stats` |
| `graph` | ASCII relationship graph | `codegraph . --format graph` |
| `json` | Machine-readable JSON | `codegraph . --output report.json` |

### 💡 Design Philosophy & Roadmap

**Design Principles:**
1. **Simplicity First** - No complex configuration, just run and see
2. **Terminal Native** - Built for developers living in the terminal
3. **Zero Dependencies** - No version conflicts, no security vulnerabilities
4. **Extensible** - Plugin-ready architecture for custom analyzers

**Roadmap:**
- [ ] v1.1.0: Add support for more languages (Ruby, PHP, C#)
- [ ] v1.2.0: Interactive TUI mode with keyboard navigation
- [ ] v1.3.0: Git history integration (code churn analysis)
- [ ] v1.4.0: AI-powered code smell detection
- [ ] v2.0.0: Web dashboard export (HTML/SVG)

### 📦 Packaging & Deployment

```bash
# Build package
python -m build

# Install locally
pip install dist/codegraph_cli_pro-1.0.0-py3-none-any.whl

# Run tests
python -m pytest tests/ -v
```

### 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'feat: add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

---

<a name="简体中文"></a>
## 🇨🇳 简体中文

### 🎉 项目介绍

CodeGraph-CLI Pro 是一款**轻量级代码知识图谱与架构可视化引擎**，专为需要快速理解复杂代码库的开发者设计。灵感来源于 GitHub 上火爆的 [CodeGraph](https://github.com/topics/codegraph) 项目，我们从零开始构建了这款工具，核心聚焦在**零依赖**、**终端原生体验**和**极速分析**。

**解决的核心痛点：**
- 🕐 花费数小时理解文档缺失的遗留代码
- 🔍 在复杂的函数调用链和模块依赖中迷失方向
- 📊 缺乏快速评估代码复杂度和架构健康度的手段
- 🤖 AI 编程助手缺乏完整的项目上下文

**自研差异化亮点：**
- ✅ **零依赖** - 纯 Python 标准库，无 pip 安装地狱
- ✅ **终端原生** - 精美的 TUI 仪表盘，直接在终端中展示
- ✅ **多语言支持** - Python、JavaScript、TypeScript、Java、Go、Rust、C/C++
- ✅ **AI 增强** - 结构化的代码图谱输出，完美适配 LLM 上下文
- ✅ **极速分析** - 1000+ 文件秒级分析完成

### ✨ 核心特性

| 特性 | 描述 | 图标 |
|---------|-------------|-------|
| **📁 代码结构树** | 模块、类、函数的层级可视化 | 🌳 |
| **📊 项目统计** | 代码行数、复杂度评分、节点分布 | 📈 |
| **🔗 关系图谱** | 调用链、继承关系、导入关系、包含关系 | 🕸️ |
| **⚠️ 复杂度警告** | 自动高亮高复杂度函数 | 🔥 |
| **📤 JSON 导出** | 机器可读的输出，支持 CI/CD 集成 | 💾 |
| **🎨 配色主题** | 自动检测终端颜色支持 | 🌈 |
| **🔍 文件指标** | 按复杂度排名的文件列表 | 📋 |
| **🚀 零配置** | 开箱即用，无需任何设置 | ✨ |

### 🚀 快速开始

#### 环境要求
- Python 3.8 或更高版本

#### 安装

```bash
# 从 PyPI 安装（推荐）
pip install codegraph-cli-pro

# 或从源码安装
git clone https://github.com/gitstq/CodeGraph-CLI-Pro.git
cd CodeGraph-CLI-Pro
pip install -e .
```

#### 使用

```bash
# 分析当前目录
codegraph .

# 分析指定项目
codegraph /path/to/your/project

# 仅显示树形视图
codegraph . --format tree

# 仅显示统计信息
codegraph . --format stats

# 导出为 JSON
codegraph . --output report.json

# 排除特定目录
codegraph . --exclude venv tests node_modules

# 禁用颜色输出
codegraph . --no-color
```

### 📖 详细使用指南

#### 输出格式

| 格式 | 描述 | 命令 |
|--------|-------------|---------|
| `all` | 默认：统计 + 树形 + 图谱 | `codegraph .` |
| `tree` | 代码结构层级 | `codegraph . --format tree` |
| `stats` | 仅项目统计 | `codegraph . --format stats` |
| `graph` | ASCII 关系图谱 | `codegraph . --format graph` |
| `json` | 机器可读 JSON | `codegraph . --output report.json` |

### 💡 设计思路与迭代规划

**设计理念：**
1. **极简优先** - 无需复杂配置，运行即见效果
2. **终端原生** - 为生活在终端的开发者打造
3. **零依赖** - 无版本冲突，无安全漏洞
4. **可扩展** - 插件化架构，支持自定义分析器

**迭代计划：**
- [ ] v1.1.0: 增加更多语言支持（Ruby、PHP、C#）
- [ ] v1.2.0: 交互式 TUI 模式，支持键盘导航
- [ ] v1.3.0: Git 历史集成（代码变更分析）
- [ ] v1.4.0: AI 驱动的代码异味检测
- [ ] v2.0.0: Web 仪表盘导出（HTML/SVG）

### 📦 打包与部署

```bash
# 构建包
python -m build

# 本地安装
pip install dist/codegraph_cli_pro-1.0.0-py3-none-any.whl

# 运行测试
python -m pytest tests/ -v
```

### 🤝 贡献指南

欢迎贡献！请遵循以下规范：

1. Fork 仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送分支 (`git push origin feature/amazing-feature`)
5. 提交 Pull Request

### 📄 开源协议

本项目采用 MIT 协议 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 🇹🇼 繁體中文

### 🎉 專案介紹

CodeGraph-CLI Pro 是一款**輕量級程式碼知識圖譜與架構視覺化引擎**，專為需要快速理解複雜程式碼庫的開發者設計。靈感來源於 GitHub 上火爆的 [CodeGraph](https://github.com/topics/codegraph) 專案，我們從零開始構建了這款工具，核心聚焦在**零依賴**、**終端原生體驗**和**極速分析**。

**解決的核心痛點：**
- 🕐 花費數小時理解文件缺失的遺留程式碼
- 🔍 在複雜的函式呼叫鏈和模組依賴中迷失方向
- 📊 缺乏快速評估程式碼複雜度和架構健康度的手段
- 🤖 AI 程式設計助手缺乏完整的專案上下文

**自研差異化亮點：**
- ✅ **零依賴** - 純 Python 標準庫，無 pip 安裝地獄
- ✅ **終端原生** - 精美的 TUI 儀表盤，直接在終端中展示
- ✅ **多語言支援** - Python、JavaScript、TypeScript、Java、Go、Rust、C/C++
- ✅ **AI 增強** - 結構化的程式碼圖譜輸出，完美適配 LLM 上下文
- ✅ **極速分析** - 1000+ 檔案秒級分析完成

### ✨ 核心特性

| 特性 | 描述 | 圖標 |
|---------|-------------|-------|
| **📁 程式碼結構樹** | 模組、類別、函式的層級視覺化 | 🌳 |
| **📊 專案統計** | 程式碼行數、複雜度評分、節點分布 | 📈 |
| **🔗 關係圖譜** | 呼叫鏈、繼承關係、導入關係、包含關係 | 🕸️ |
| **⚠️ 複雜度警告** | 自動高亮高複雜度函式 | 🔥 |
| **📤 JSON 匯出** | 機器可讀的輸出，支援 CI/CD 整合 | 💾 |
| **🎨 配色主題** | 自動檢測終端顏色支援 | 🌈 |
| **🔍 檔案指標** | 按複雜度排名的檔案列表 | 📋 |
| **🚀 零配置** | 開箱即用，無需任何設定 | ✨ |

### 🚀 快速開始

#### 環境要求
- Python 3.8 或更高版本

#### 安裝

```bash
# 從 PyPI 安裝（推薦）
pip install codegraph-cli-pro

# 或從原始碼安裝
git clone https://github.com/gitstq/CodeGraph-CLI-Pro.git
cd CodeGraph-CLI-Pro
pip install -e .
```

#### 使用

```bash
# 分析目前目錄
codegraph .

# 分析指定專案
codegraph /path/to/your/project

# 僅顯示樹狀視圖
codegraph . --format tree

# 僅顯示統計資訊
codegraph . --format stats

# 匯出為 JSON
codegraph . --output report.json

# 排除特定目錄
codegraph . --exclude venv tests node_modules

# 停用顏色輸出
codegraph . --no-color
```

### 📖 詳細使用指南

#### 輸出格式

| 格式 | 描述 | 命令 |
|--------|-------------|---------|
| `all` | 預設：統計 + 樹狀 + 圖譜 | `codegraph .` |
| `tree` | 程式碼結構層級 | `codegraph . --format tree` |
| `stats` | 僅專案統計 | `codegraph . --format stats` |
| `graph` | ASCII 關係圖譜 | `codegraph . --format graph` |
| `json` | 機器可讀 JSON | `codegraph . --output report.json` |

### 💡 設計思路與迭代規劃

**設計理念：**
1. **極簡優先** - 無需複雜配置，執行即見效果
2. **終端原生** - 為生活在終端的開發者打造
3. **零依賴** - 無版本衝突，無安全漏洞
4. **可擴展** - 插件化架構，支援自訂分析器

**迭代計劃：**
- [ ] v1.1.0: 增加更多語言支援（Ruby、PHP、C#）
- [ ] v1.2.0: 互動式 TUI 模式，支援鍵盤導航
- [ ] v1.3.0: Git 歷史整合（程式碼變更分析）
- [ ] v1.4.0: AI 驅動的程式碼異味檢測
- [ ] v2.0.0: Web 儀表盤匯出（HTML/SVG）

### 📦 打包與部署

```bash
# 構建包
python -m build

# 本地安裝
pip install dist/codegraph_cli_pro-1.0.0-py3-none-any.whl

# 執行測試
python -m pytest tests/ -v
```

### 🤝 貢獻指南

歡迎貢獻！請遵循以下規範：

1. Fork 倉庫
2. 創建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送分支 (`git push origin feature/amazing-feature`)
5. 提交 Pull Request

### 📄 開源協議

本專案採用 MIT 協議 - 詳見 [LICENSE](LICENSE) 檔案。
