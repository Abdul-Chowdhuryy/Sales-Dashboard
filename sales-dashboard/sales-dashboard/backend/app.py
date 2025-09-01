from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/api/sales')
def sales():
    data = {
        'labels': ['Jan','Feb','Mar','Apr','May','Jun'],
        'values': [1200, 1500, 1700, 1400, 1800, 2100]
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(port=5000)