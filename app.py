from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# configuração

@app.route("/")
def main_page():
    return render_template("index.html")

# inicia o local server automaticamente
if __name__ == "__main__":
    app.run(debug=True, port=5001)