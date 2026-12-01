from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    alist = []
    for value in range(10):
        alist.append(value)
    return "<p>" + str(alist) + " Hello World! </p>"