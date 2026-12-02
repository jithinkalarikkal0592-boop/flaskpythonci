from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World! Welcome to my Flask Application."

@app.route('/about')
def about():
    return "This is my About Page."

if __name__ == '__main__':
    app.run(debug=True)