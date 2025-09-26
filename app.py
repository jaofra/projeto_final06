from flask import Flask, render_template, request, redirect, url_for, flash
app = Flask(__name__)

@app.route('/')
def index():
    return render_template("menu.html")

@app.route('/organizacao', methods=['GET'])
def organizacao():
    return render_template("organizacao.html")

@app.route('/cadastro', methods=['POST'])
def cadastro():
    return render_template("cadastro.html")

if __name__ == '__main__':
    app.run(debug=True)