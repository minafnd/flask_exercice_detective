from flask import Flask, render_template, redirect, session, request
from generators.case import CASE_SYSTEM_PROMPT, CASE_USER_PROMPT, Case
from generators.chat import SUSPECT_SYSTEM_TEMPLATE
from ollama import chat
import json

app = Flask(__name__)
app.secret_key = 'lacucaracha' 

@app.route("/", methods=["GET"])
def define_case():
    return render_template("index.html")

@app.route("/", methods=["POST"])
def define_case_post():
    messages = [
        {"role": "system", "content": CASE_SYSTEM_PROMPT},
        {"role": "user", "content": CASE_USER_PROMPT}
    ]

    response = chat(
        model = "gemma3:4b",
        messages = messages,
        format = Case.model_json_schema(),
        options = {"temperature":0.7}
    )

    session["case"] = json.loads(response["message"]["content"])
    session["history"] = []
    return redirect("/questionning")

@app.route("/questionning", methods=["GET"])
def questionning():
    if "case" not in session:
        return redirect("/")
    history = session.get('history', [])
    return render_template("chat.html", case=session["case"], history=history)

@app.route("/questionning", methods=["POST"])
def questionning_post():
    system_prompt = SUSPECT_SYSTEM_TEMPLATE.format(
        CASE_JSON=json.dumps(session["case"], ensure_ascii=False, indent=2),
        MEMORY_SUMMARY=""
    )

    history = session.get('history', [])

    messages = [{"role":"system", "content": system_prompt}] + history
    messages.append({"role":"user", "content": request.form.get("question", "").strip()})

    response = chat(
        model = "gemma3:4b",
        messages = messages,
        options = {"temperature":0.7}
    )

    session['history'] = history + [
        {"role": "user", "content": request.form.get("question", "")},
        {"role": "assistant", "content": response["message"]["content"].strip() }
        ]

    return redirect("/questionning")

if __name__ == "__main__":
    app.run(debug=True)