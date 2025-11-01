from aternos import Client

# Login using your Aternos credentials
atclient = Client.from_credentials("Robin_cru", "mcgrandpass3")

server = atclient.list_servers()[0]

if server.status != "online":
    server.start()
    print("Server starting...")
else:
    print("Server already online.")
