from flask import Blueprint, jsonify

main = Blueprint("main", __name__)

@main.route("/", methods=["GET"])
def healthCheck():
    return jsonify({"status": "ok", "message": "Server is Running"})
