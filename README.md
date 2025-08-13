# LangChain CSV 数据分析代理

本项目展示如何使用 LangChain 通过 DashScope 的 OpenAI 兼容接口调用通义千问 Qwen-Max 进行 CSV 数据分析。

## 功能特性

- 智能 CSV 编码检测（支持 UTF-8、GBK、GB18030 等多种编码）
- 基于 LangChain 的 DataFrame 智能分析代理
- Docker 容器化部署
- 环境变量配置管理

## 准备

1. 安装依赖

```powershell
# 在项目根目录执行
pip install -r requirements.txt
```

2. 配置环境变量（PowerShell）

```powershell
$env:DASHSCOPE_API_KEY="你的DashScope密钥"
# 可选：覆盖默认地址
# $env:DASHSCOPE_BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
# 可选：切换模型
# $env:QWEN_MODEL="qwen-max"
```

## 运行

```powershell
python .\fstagent.py
```

看到“模型回复:”即表示成功。
