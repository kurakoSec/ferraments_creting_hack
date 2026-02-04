import ngrok

listener = ngrok.forward("localhost:8080", authtoken_from_env=True,
    domain="example.ngrok.app")

print(f"Ingress established at: {listener.url()}");