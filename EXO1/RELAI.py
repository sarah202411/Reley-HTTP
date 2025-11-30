from socket import *
import threading


# Adresse IP et port du serveur cible
TARGET_SERVER_IP = '192.168.1.76'
TARGET_SERVER_PORT = 1234
port_relay = 8888
RELAY_ADD = '192.168.1.76'

def handle_client(client_socket):
    """Gérer la connexion d'un client."""
    try:
        with socket(AF_INET, SOCK_STREAM) as target_socket:
            try:

                target_socket.connect((TARGET_SERVER_IP, TARGET_SERVER_PORT))
                print("Connecté au serveur cible.")

                while True:
                    # Recevoir les données du client
                    client_data = client_socket.recv(2048)
                    if not client_data:
                        print("Aucune donnée reçue, fermeture de la connexion.")
                        break  # Fin de la connexion si aucune donnée

                    print(f"Données reçues du client : {client_data.decode()}")

                    # Modifier la requête si le chemin est "/"
                    if b"GET / HTTP/1.1" in client_data:
                        # Redirige vers un fichier par défaut, par exemple, index.html
                        client_data = client_data.replace(b"GET / HTTP/1.1", b"GET /index.html HTTP/1.1")

                    # Transmettre les données au serveur cible
                    target_socket.sendall(client_data)
                    print(f"Données envoyées au serveur cible : {client_data.decode()}")

                    # Recevoir la réponse du serveur cible
                    server_response = target_socket.recv(2048)
                    if not server_response:
                        print("Aucune réponse reçue du serveur cible.")
                        break

                    # Transmettre la réponse au client
                    try:
                        client_socket.sendall(server_response)
                        print(f"Réponse du serveur cible envoyée au client")
                    except Exception as e:
                        print(f"Erreur lors de l'envoi de la réponse au client : {e}")

 
            except gaierror as e:
                print(f"Erreur de résolution d'adresse : {e}")
            except Exception as e:
                print(f"Erreur lors de la gestion de la connexion : {e}")

    finally:
        client_socket.close()


def start_relay_server():
    """Démarrer le serveur relais."""
    try:
        relay_socket = socket(AF_INET, SOCK_STREAM)
        relay_socket.bind((RELAY_ADD, port_relay))  
        relay_socket.listen()

        print("Serveur relais en attente de connexions...")

        while True:
            try:
                client_socket, addr = relay_socket.accept()
                print(f"Connexion acceptée de {addr}")

                # Créer un nouveau thread pour gérer le client
                client_handler = threading.Thread(target=handle_client, args=(client_socket,))
                client_handler.start()

            except Exception as e:
                print(f"Erreur lors de l'acceptation : {e}")

    except OSError as e:
        print(f"Erreur de socket : {e}")
    except Exception as e:
         print(f"Erreur : {e}")
      

if __name__ == "__main__":
    start_relay_server()
