from flask import Flask, send_file, request
app = Flask(__name__)

AUTH_TOKEN = "D9XH8_SUPER_SECRET"

@app.route('/state_a', methods=['GET'])
def get_a():
    if request.args.get('token') != AUTH_TOKEN:
        return "Unauthorized", 403
    return send_file('payload_a.txt', mimetype='text/plain')

@app.route('/state_b', methods=['GET'])
def get_b():
    if request.args.get('token') != AUTH_TOKEN:
        return "Unauthorized", 403
    return send_file('payload_b.txt', mimetype='text/plain')

if __name__ == '__main__':
    app.run(port=5000)
