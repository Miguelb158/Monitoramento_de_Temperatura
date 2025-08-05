# Miguel Borges da Silva N°21
import socket
import time
import random

HOST = 'localhost'
PORT = 1883
TOPICO = 'servidor/temperatura'

def conectar():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    return s

def publicar(s, mensagem):
    comando = f'PUBLISH:{TOPICO}:{mensagem}\n'
    s.sendall(comando.encode())

if __name__ == '__main__':
    sock = conectar()
    try:
        while True:
            temperatura = round(random.uniform(20, 80), 2)
            print(f"[PUBLISH] Temperatura enviada: {temperatura} °C")
            publicar(sock, f"{temperatura} °C")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n[!] Encerrando publisher.")
        sock.close()