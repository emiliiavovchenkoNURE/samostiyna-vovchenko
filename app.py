from flask import Flask, request, jsonify

app = Flask(__name__)
favorites = []
MAX_CAPACITY = 5

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok"}), 200


@app.route('/api/favorites', methods=['POST'])
def add_favorite():
    data = request.get_json()
    
    if not data or 'id' not in data:
        return jsonify({"error": "Invalid data, 'id' is required"}), 400
    
    if len(favorites) >= MAX_CAPACITY:
        return jsonify({"error": "Limit reached"}), 400
        
    if any(f.get('id') == data['id'] for f in favorites):
        return jsonify({"error": "Already exists"}), 400
        
    favorites.append(data)
    return jsonify({"message": "Resource added successfully", "resource": data}), 201

@app.route('/api/favorites', methods=['GET'])
def get_favorites():
    return jsonify({
        "count": len(favorites),
        "favorites": favorites
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)