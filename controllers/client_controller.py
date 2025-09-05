from models.client import Client, db
from datetime import datetime

def verify_client(client_id):
    client = Client.query.get(client_id)
    return client

def update_billing(client_id, amount):
    client = Client.query.get(client_id)
    if not client:
        return None
    client.balance += amount
    db.session.commit()
    return client
