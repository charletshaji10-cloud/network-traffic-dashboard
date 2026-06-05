import asyncio
asyncio.set_event_loop(asyncio.new_event_loop())

from flask import Flask, render_template
from analyse import analyse_capture

app = Flask(__name__)

@app.route('/')
def dashboard():
    results = analyse_capture('capture.pcapng')
    return render_template('dashboard.html', data=results)

if __name__ == '__main__':
    app.run(debug=True)