           
import socket
import threading

HOST = 'localhost'
PORT = 1883
TOPICO = 'servidor/temperatura'

def escutar(sock):
    while True:
        data = sock.recv(1024).decode()
        if not data:
            break
        print(f"[SUBSCRIBE] Mensagem recebida: {data.strip()}")

def conectar():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    return s

if __name__ == '__main__':
    sock = conectar()
    
    
    sock.sendall(f"SUBSCRIBE:{TOPICO}\n".encode())
    
 
    thread = threading.Thread(target=escutar, args=(sock,))
    thread.start()