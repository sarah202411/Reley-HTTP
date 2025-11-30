from socket import *
from datetime import datetime
import threading

# Configuration du serveur
SERVER_PORT = 1234 
SERVER_ADD = '192.168.17.212'

# Fonction pour gérer chaque client dans un thread distinct
def handle_client(clientSocket, addr):
    try:
        print(f"Connexion établie avec {addr}")
        
        # Boucle pour recevoir des données du client
        while True:
            data = clientSocket.recv(2048)
            if not data:
                break  # Fin de la connexion si aucune donnée
            
            print(f"Données reçues de {addr} : {data.decode()}")
            
            # Obtenir l'heure actuelle au format "HH:MM:SS"
            current_time = datetime.now().strftime("%H:%M:%S")
            response = f"Heure du serveur : {current_time}"
            
            # Envoyer l'heure au client
            clientSocket.sendall(response.encode('utf-8'))
            print(f"Heure envoyée à {addr}: {current_time}")

    except Exception as e:
        print(f"Erreur avec le client {addr}: {e}")
    
    finally:
        # Fermer le socket du client après la communication
        clientSocket.close()
  

def server():
    """Démarrer le serveur cible."""
    serverSocket = socket(AF_INET, SOCK_STREAM)
    serverSocket.bind((SERVER_ADD, SERVER_PORT))  # Écouter sur localhost, port 1234
    serverSocket.listen()
    print(f'Serveur prêt sur le port {SERVER_PORT}')

    while True:
        try:
            # Accepter une nouvelle connexion
            connectionSocket, addr = serverSocket.accept()
            
            # Créer un thread pour gérer le client
            client_thread = threading.Thread(target=handle_client, args=(connectionSocket, addr))
            client_thread.start()

        except Exception as e:
            print(f"Erreur lors de l'acceptation : {e}")

if __name__ == "__main__":
    server()
