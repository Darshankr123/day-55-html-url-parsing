from flask import  Flask

app = Flask(__name__)

@app.route("/")
def index():
    return  "Index Page"

@app.route("/username/<name>")
def greet(name):
    return f"Hello, {name}"

@app.route("/hello/<name>/<int:num>")
def xyz(name,num):
    return f"Hello {name}, {num}"

@app.route("/helloworld")
def helloWorld():
    return "<h1 style='text-align:center'>Hello World</h1>"

if __name__ == "__main__":
    app.run(debug=True)

