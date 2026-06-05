import json
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def dashboard():
    with open('data.json', 'r') as f:
        results = json.load(f)
    return render_template('dashboard.html', data=results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
