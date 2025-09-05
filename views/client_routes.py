from flask import Blueprint, request, jsonify
from controllers.client_controller import verify_client, update_billing

client_bp = Blueprint("client_bp", __name__)

@client_bp.route("/verifyClient/<int:client_id>", methods=["GET"])
def verify(client_id):
    client = verify_client(client_id)
    if client:
        return jsonify({"exists": True, "client": client.to_dict()})
    return jsonify({"exists": False}), 404

@client_bp.route("/updateBilling", methods=["POST"])
def billing():
    data = request.json
    client = update_billing(data["clientId"], data["amount"])
    if client:
        return jsonify({"message": "Billing updated", "client": client.to_dict()})
    return jsonify({"error": "Client not found"}), 404
