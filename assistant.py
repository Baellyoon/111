# -*- coding: utf-8 -*-
"""问答编排：检索 + （大模型 or 离线回退）。"""
import prompts
import retriever
import llm_client

_r = retriever.Retriever()

# 相似度低于该阈值视为“知识库未收录”
THRESHOLD = 0.08


def quick_questions():
    """返回首页快捷提问列表（取若干知识库问题）。"""
    return [e["question"] for e in _r.entries[:6]]


def answer(query):
    """返回 {"answer": str, "sources": [str], "mode": "llm"|"offline"}。"""
    hits = _r.search(query, k=3)
    if not hits or hits[0][0] < THRESHOLD:
        return {
            "answer": "抱歉，该问题暂未收录。你可以换个问法，或补充更具体的信息（如“图书馆借书”“校园卡挂失”等）。",
            "sources": [],
            "mode": "offline" if not llm_client.has_llm() else "llm",
        }

    sources = [h[1]["question"] for h in hits]

    if llm_client.has_llm():
        context = "\n".join(
            f"【问题】{h[1]['question']}\n【答案】{h[1]['answer']}" for h in hits
        )
        prompt = prompts.build(context, query)
        try:
            ans = llm_client.chat(prompt)
            if ans and ans.strip():
                return {"answer": ans.strip(), "sources": sources, "mode": "llm"}
        except Exception:
            pass  # 调用失败则回退到离线答案

    return {
        "answer": hits[0][1]["answer"],
        "sources": sources,
        "mode": "offline",
    }
