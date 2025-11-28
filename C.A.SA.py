import socket
import json

HOST = "0.0.0.0"
PORT = 5000

sever = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sever.bind((HOST, PORT))
sever.listen(1)

print("Sevidor C.A.S.A aguardando conexão...")
conn, addr= sever.accept()
print("CLiente está conectado:", addr)

def enviar(obj):
    conn.send((json.dumps(obj)+ "\n").encode())

    def receber():
        data = conn.recv(1024).decode().strip()
        if not data:
            return None
        try:
            return json.loads(data)
        except:
            return None 
        
        while True:
            pacote = receber()
            if pacote:
                print("Recebido:", pacote)
                
                if pacote["type"] == "temperatura":
                    if pacote["value"] > 30:
                        enviar({"action": "ligar_ar", "target": "quarto"})