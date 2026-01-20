from flask import Flask, render_template

app = Flask(__name__) 

@app.route("/", methods=["GET"])
def define_case():
    return render_template("index.html")

@app.route("/", methods=["POST"])
def define_case_post():
    return "Handle POST Request"

@app.route("/questionning", methods=["GET"])
def questionning():
    return "Questionning Page"

@app.route("/questionning", methods=["POST"])
def questionning_post():
    return "Handle Questionning POST Request"

if __name__ == "__main__":
    app.run(debug=True)