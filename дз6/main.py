from flask import Flask, request, jsonify

app = Flask(__name__)

items = []
next_id = 1


@app.route('/items', methods=['GET'])
def get_items():
    return jsonify(items)


@app.route('/items/<int:item_id>', methods=['GET'])
def get_one(item_id):
    for item in items:
        if item['id'] == item_id:
            return jsonify(item)
    return jsonify({'error': 'not found'}), 404


@app.route('/items', methods=['POST'])
def create_item():
    global next_id
    name = request.form.get('name', '').strip()
    desc = request.form.get('desc', '').strip()

    if not name:
        return jsonify({'error': 'поле name обязательно'}), 400

    new_item = {'id': next_id, 'name': name, 'desc': desc}
    items.append(new_item)
    next_id += 1
    return jsonify(new_item), 201


@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    for item in items:
        if item['id'] == item_id:
            item['name'] = request.form.get('name', '').strip()
            item['desc'] = request.form.get('desc', '').strip()
            return jsonify(item)
    return jsonify({'error': 'not found'}), 404


@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global items
    items = [x for x in items if x['id'] != item_id]
    return jsonify({'message': 'deleted'})

@app.route('/')
def index():
    return jsonify({'message': 'Используйте /items для работы с API'})

if __name__ == '__main__':
    app.run(debug=True)