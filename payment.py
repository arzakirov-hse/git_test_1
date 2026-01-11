from flask import Flask

app = Flask(__name__)\

def calculate(a,b):
    c = a + b
    return c

@app.route('/')
def index():

    return "test page. a + b ="%calculate(4,6)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080, debug=True)