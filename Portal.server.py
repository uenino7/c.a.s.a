import serial
import json
import time

# Porta serial (ajuste conforme o sistema)
PORTA = "COM4"
BAUD = 115200

ser = serial.Serial(PORTA, BAUD, timeout=1)
print("Servidor C.A.S.A iniciado...")

def enviar(data):
    msg = json.dumps(data) + "\n"
    ser.write(msg.encode())

def receber():
    linha = ser.readline().decode().strip()
    if not linha:
        return None
    try:
        return json.loads(linha)
    except:
        return None

while True:
    pacote = receber()

    if pacote:
        print("Recebido:", pacote)

        # Exemplo de lógica simples
        if pacote["type"] == "motion" and pacote["value"] == 1:
            resposta = {
                "action": "acender_luz",
                "target": "sala",
                "value": 1
            }
            enviar(resposta)
            print(">> Luz da sala acionada")

    time.sleep(0.05)
