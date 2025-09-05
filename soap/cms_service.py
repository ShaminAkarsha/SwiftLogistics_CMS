from spyne import Application, rpc, ServiceBase, Unicode, Integer, Boolean, ComplexModel
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication
from models.client import db, Client

class ClientResponse(ComplexModel):
    exists = Boolean
    name = Unicode
    email = Unicode
    balance = Integer

class CMSService(ServiceBase):
    @rpc(Integer, _returns=ClientResponse)
    def verifyClient(ctx, clientId):
        client = Client.query.get(clientId)
        if client:
            return ClientResponse(
                exists=True,
                name=client.name,
                email=client.email,
                balance=client.balance
            )
        return ClientResponse(exists=False, name="", email="", balance=0)

    @rpc(Integer, Integer, _returns=Unicode)
    def updateBilling(ctx, clientId, amount):
        client = Client.query.get(clientId)
        if client:
            client.balance += amount
            db.session.commit()
            return f"Billing updated for {client.name}, new balance={client.balance}"
        return f"Client {clientId} not found"

# Spyne SOAP Application
soap_app = Application(
    [CMSService],
    tns='cms.example.com',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

wsgi_app = WsgiApplication(soap_app)
