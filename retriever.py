# -*- coding: utf-8 -*-
"""检索模块：基于字符二元组的 TF-IDF 余弦相似度检索（纯标准库，无重依赖）。

当安装了 sentence-transformers + faiss 时可升级为向量检索，见 README「可选升级」。
"""
import json
import math
import os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
KB_PATH = os.path.join(BASE, "knowledge_base.json")


def _tokenize(text):
    """中文友好分词：按字符二元组切分（对短问题检索足够有效）。"""
    t = "".join(text.split()).lower()
    if not t:
        return []
    if len(t) == 1:
        return [t]
    return [t[i:i + 2] for i in range(len(t) - 1)]


class Retriever:
    def __init__(self, kb_path=KB_PATH):
        with open(kb_path, encoding="utf-8") as f:
            self.entries = json.load(f)
        self.docs = []
        self.df = Counter()
        for e in self.entries:
            text = " ".join([e["question"], e.get("keywords", ""), e.get("answer", "")])
            grams = Counter(_tokenize(text))
            self.docs.append(grams)
            for g in grams:
                self.df[g] += 1
        self.n = len(self.docs)

    def _tfidf(self, grams):
        vec = {}
        for g, c in grams.items():
            idf = math.log((self.n + 1.0) / (self.df[g] + 1.0)) + 1.0
            vec[g] = (1.0 + math.log(c)) * idf
        return vec

    def search(self, query, k=3):
        """返回 [(相似度, 条目), ...]，按相似度降序。"""
        qv = self._tfidf(Counter(_tokenize(query)))
        if not qv:
            return []
        nq = math.sqrt(sum(v * v for v in qv.values()))
        results = []
        for i, doc in enumerate(self.docs):
            dv = self._tfidf(doc)
            common = set(qv) & set(dv)
            if not common:
                continue
            dot = sum(qv[g] * dv[g] for g in common)
            nd = math.sqrt(sum(v * v for v in dv.values()))
            results.append((dot / (nq * nd), self.entries[i]))
        results.sort(key=lambda x: -x[0])
        return results[:k]
