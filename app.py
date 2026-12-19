# -*- coding: utf-8 -*-
"""《人工智能导论》课程设计 —— 基于大语言模型的校园智能问答助手（Web 入口）。"""
from flask import Flask, jsonify, render_template, request

import assistant

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    q = (data.get("message") or "").strip()
    if not q:
        return jsonify({"error": "消息不能为空"}), 400
    return jsonify(assistant.answer(q))


@app.route("/api/questions")
def questions():
    return jsonify({"questions": assistant.quick_questions()})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
