from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from AWS Production Setup!"

if __name__ == '__main__':
    app.run()