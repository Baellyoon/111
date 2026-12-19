# -*- coding: utf-8 -*-
"""大模型客户端：DeepSeek（OpenAI 兼容接口），纯标准库 urllib 实现。

- 未配置 API Key 时 has_llm() 返回 False，由 assistant 走离线回退。
- 支持从 .env 文件读取配置（无需 python-dotenv）。
"""
import json
import os
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _load_env():
    """读取同目录 .env（若存在），不覆盖已有环境变量。"""
    path = os.path.join(BASE_DIR, ".env")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k, v = k.strip(), v.strip()
            if k and k not in os.environ:
                os.environ[k] = v


_load_env()

API_KEY = os.environ.get("DEEPSEEK_API_KEY", "").strip()
BASE_URL = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").strip()
MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat").strip()


def has_llm():
    return bool(API_KEY)


def chat(prompt, temperature=0.3, max_tokens=800, timeout=60):
    """调用 DeepSeek chat 接口，返回模型回复文本；失败时抛异常由上层回退。"""
    url = BASE_URL.rstrip("/") + "/chat/completions"
    body = json.dumps({
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer " + API_KEY,
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"]
