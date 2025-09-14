from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/data', methods=['POST'])
def receive_data():
    # Ensure request is JSON
    if not request.is_json:
        return jsonify({"error": "Invalid input. Only JSON is accepted."}), 400

    data = request.get_json()

    # Example: just echo back the JSON
    return jsonify({
        "message": "JSON received successfully!",
        "your_data": data
    }), 200

if __name__ == '__main__':
    app.run(debug=True)
