from flask import Flask, jsonify, request

app = Flask(__name__)

users = []

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify({"status": "success", "data": users, "message": "Users list"})

@app.route("/users", methods=["POST"])
def create_user():
    data = request.json
    user_id = len(users) + 1
    user = {"id": user_id, "name": data["name"]}
    users.append(user)
    return jsonify({"status": "success", "data": user, "message": "User created"}), 201

@app.route("/users/<int:user_id>", methods=["GET", "PUT", "DELETE"])
def user_detail(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        return jsonify({"status": "error", "data": None, "message": "User not found"}), 404

    if request.method == "GET":
        return jsonify({"status": "success", "data": user, "message": "User details"})
    elif request.method == "PUT":
        data = request.json
        user.update(data)
        return jsonify({"status": "success", "data": user, "message": "User updated"})
    elif request.method == "DELETE":
        users.remove(user)
        return jsonify({"status": "success", "data": None, "message": "User deleted"})

if __name__ == "__main__":
    app.run(debug=True)
