# 校园智能问答助手（基于大语言模型 + 检索增强生成）

《人工智能导论》课程设计项目。一个面向在校学生的校园服务智能问答网站，
采用「大语言模型 + 本地知识库检索（RAG 思路）」的技术路线，全程由 AI 工具辅助开发。

## 功能特性

- 💬 自然语言对话问答（选课、图书馆、校园卡、宿舍、食堂、社团、网络、奖助学金等）
- 🔍 基于字符二元组 TF-IDF 的本地知识库检索
- 🧠 接入 DeepSeek 大模型（配置 API Key 后启用，OpenAI 兼容接口）
- 🧭 未配置 API Key 时自动回退到「离线知识库」模式，开箱即用
- ⚡ 快捷提问、对话气泡界面

## 运行环境

- Windows / macOS / Linux
- Python 3.8+（建议 3.10）
- 仅需安装 Flask；大模型调用使用标准库，无需 requests

## 安装与运行

### 方式一：零依赖运行（推荐，最快）

**无需安装任何第三方库**，只要电脑装了 Python 即可：

- Windows：**双击 `start.bat`**
- 或命令行执行：

```bash
python server.py
```

启动后浏览器会自动打开 <http://127.0.0.1:5000>。

### 方式二：Flask 版（课程设计报告描述的架构）

```bash
pip install -r requirements.txt
python app.py
```

两种方式界面与功能完全一致：`server.py` 用 Python 标准库实现，`app.py` 用 Flask 实现。

## 配置大模型（可选）

未配置 API Key 时，系统使用「离线知识库」模式直接返回知识库答案，无需联网、无需付费。

如需启用大模型生成回答，两种方式任选其一：

方式一：复制 `.env.example` 为 `.env` 并填写：

```
DEEPSEEK_API_KEY=sk-你的key
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
```

方式二：直接设置系统环境变量（同上三个变量）。

> 也可换成任意 OpenAI 兼容接口，只需修改 `DEEPSEEK_BASE_URL` 与 `DEEPSEEK_MODEL`。

## 使用说明

1. 在输入框输入问题，如「图书馆怎么借书」「校园卡丢了怎么办」。
2. 也可点击下方快捷提问按钮一键提问。
3. 回答下方会显示本次命中的「参考问题」。

## 架构说明

```
用户提问
   │
   ▼
Flask 后端 (app.py)
   │
   ▼
问答编排 (assistant.py)
   ├── 检索模块 (retriever.py)：TF-IDF 相似度检索，取 Top-K 知识库条目
   │
   ├── 已配置 API Key：提示词组装 (prompts.py) → DeepSeek (llm_client.py) 生成回答
   └── 未配置 API Key：离线回退，直接返回知识库答案
```

## 关键提示词记录（用于课程设计报告第 5 章）

1. **需求分析**：
   - 提示词：“请为校园智能问答助手列出功能清单，面向在校学生，解决选课、图书馆、校园卡、宿舍、食堂等问题，按核心功能与扩展功能分类。”
2. **方案设计**：
   - 提示词：“用 RAG 思路做一个校园问答网站，给出技术选型。要求低成本、易部署、中文效果好。”
3. **代码生成**：
   - 提示词：“用 Flask 实现一个问答接口，接收用户消息，先做知识库检索，再把检索结果作为上下文调用大模型，未配置 API Key 时返回离线答案，逐步解释。”
4. **系统提示词**（见 `prompts.py`）：
   - “你是一名高校校园服务助手。请严格依据下方【参考资料】回答用户问题……不得编造。”

## 目录结构

```
campus-qa-assistant/
├── app.py              # Flask 入口
├── assistant.py        # 问答编排
├── retriever.py        # 检索模块（TF-IDF）
├── llm_client.py       # DeepSeek 客户端（urllib）
├── prompts.py          # 提示词模板
├── knowledge_base.json # 校园知识库
├── templates/index.html# 对话界面
├── static/style.css    # 样式
├── requirements.txt
├── .env.example
└── README.md
```

## 可选升级（向量检索 RAG）

当前检索为轻量 TF-IDF。若要升级为真正的向量检索（Sentence-BERT + FAISS）：

```bash
pip install sentence-transformers faiss-cpu
```

然后在 `retriever.py` 中改用向量编码 + FAISS 索引即可（知识库结构不变）。
