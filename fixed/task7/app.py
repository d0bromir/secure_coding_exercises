from flask import Flask, jsonify, request

app = Flask(__name__)

USERS = {
    "1": {"name": "alice", "data": "secret1"},
    "2": {"name": "bob", "data": "secret2"},
}


@app.route("/user/<uid>/data")
def get_data(uid):
    requester = request.headers.get("X-User-ID")

    if not requester:
        return jsonify({"error": "not authenticated"}), 401

    if requester != uid:
        return jsonify({"error": "forbidden"}), 403

    user = USERS.get(uid)
    if user is None:
        return jsonify({"error": "not found"}), 404

    return jsonify({"data": user["data"]})
