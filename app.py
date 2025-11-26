from flask import Flask, send_from_directory
from routes.tasks import bp as tasks_bp

app = Flask(__name__)
app.register_blueprint(tasks_bp, url_prefix="/api")

@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

@app.route('/js/<path:path>')
def js(path):
    return send_from_directory('../frontend/js', path)

@app.route('/css/<path:path>')
def css(path):
    return send_from_directory('../frontend/css', path)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
