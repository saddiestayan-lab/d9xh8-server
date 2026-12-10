from flask import Flask, send_file, request
app = Flask(__name__)

# YAHAN APNI DETAILS DAAL
VALID_HWID = "b506dd16-6f31-48"  
AUTH_TOKEN = "D9XH8_SUPER_SECRET"

@app.route('/state_a', methods=['GET'])
def get_a():
    if request.args.get('hwid') != VALID_HWID or request.args.get('token') != AUTH_TOKEN:
        return "Unauthorized", 403
    # Text file bhej rahe hain
    return send_file('payload_a.txt', mimetype='text/plain')

@app.route('/state_b', methods=['GET'])
def get_b():
    if request.args.get('hwid') != VALID_HWID or request.args.get('token') != AUTH_TOKEN:
        return "Unauthorized", 403
    # Text file bhej rahe hain
    return send_file('payload_b.txt', mimetype='text/plain')

if __name__ == '__main__':
    app.run(port=5000)
