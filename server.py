
from http.server import HTTPServer, SimpleHTTPRequestHandler

HOST = "0.0.0.0"
PORT = 8000

server = HTTPServer(
    (HOST, PORT),
    SimpleHTTPRequestHandler
)

print("🎄 CHRISTMAS WISHES 2026")
print("Servidor iniciado!")
print("Abre no navegador:")
print("http://127.0.0.1:8000")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServidor encerrado.")
    server.server_close()
0
