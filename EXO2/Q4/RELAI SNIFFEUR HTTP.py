from socket import *
import threading
from pathlib import Path
from datetime import datetime  

# ====== Configuration ======

# Adresse IP et port du serveur cible
TARGET_SERVER_IP = 'localhost'
TARGET_SERVER_PORT = 8887

# Adresse et port du serveur relais 
port_relay = 8886
RELAY_ADD = 'localhost'

# Chemin du fichier de log pour enregistrer les URI et les réponses
LOG_FILE = Path("http_sniffer_log.txt")

# Enregistrer un message dans le fichier de log avec date, heure et IP
def log_message(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_FILE.open("a") as log_file:
        log_file.write(f"[{timestamp}] {message}\n")

# Extraire l'URI d'une requête HTTP GET.
def extract_uri(request_data):
    try:
        request_text = request_data.decode("utf-8")
        if request_text.startswith("GET"):
            start = request_text.find("GET ") + 4
            end = request_text.find(" HTTP/1.1")
            if start != -1 and end != -1:
                return request_text[start:end]
        return None
    except Exception as e:
        print("Erreur lors de l'extraction de l'URI:", e)
        return None

# ====== Gestion des Clients ======

def handle_client(client_socket, client_address):
    try:
        with socket(AF_INET, SOCK_STREAM) as target_socket:
           
            target_socket.connect((TARGET_SERVER_IP, TARGET_SERVER_PORT))
            print("Connecté au serveur cible.")

            while True:
                client_data = client_socket.recv(2048)
                if not client_data:
                    print("Aucune donnée reçue, fermeture de la connexion.")
                    break

                print(f"Données reçues du client {client_address}: {client_data.decode()}")

                # Extraire et loguer l'URI
                uri = extract_uri(client_data)
                if uri:
                    log_message(f"Client {client_address[0]} a demandé l'URI: {uri}")
                    print(f"URI GET détectée : {uri}")

                # Modifier la requête GET pour "/" en "/index.html"
                if b"GET / HTTP/1.1" in client_data:
                    client_data = client_data.replace(b"GET / HTTP/1.1", b"GET /index.html HTTP/1.1")

                # Envoyer la requête modifiée au serveur cible
                target_socket.sendall(client_data)
                print(f"Données envoyées au serveur cible : {client_data.decode()}")

                # Recevoir la réponse du serveur cible
                server_response = target_socket.recv(2048)
                if not server_response:
                    print("Aucune réponse reçue du serveur cible.")
                    break

                if server_response.strip():
                    # Loguer un extrait de la réponse
                    snippet = server_response[:100].decode('utf-8', 'ignore')
                    log_message(f"Réponse serveur pour {client_address[0]} concernant {uri}: {snippet}...")
                    print(f"Réponse non vide du serveur archivée pour l'URI : {uri}")

                try:
                    # Envoyer la réponse au client
                    client_socket.sendall(server_response)
                    print("Réponse du serveur cible envoyée au client")
                except Exception as e:
                    print(f"Erreur lors de l'envoi de la réponse au client : {e}")

   
    except OSError as e:
        error_msg = f"Erreur OS pour {client_address}: {e}"
        print(error_msg)
        log_message(error_msg)
    except Exception as e:
        error_msg = f"Erreur générale pour {client_address}: {e}"
        print(error_msg)
        log_message(error_msg)
    finally:
        client_socket.close()
        print("Connexion client fermée.")

# ====== Démarrage du Serveur Relais ======

def start_relay_server():
    """
    Démarre le serveur relais et gère les connexions entrantes.
    """
    try:
        relay_socket = socket(AF_INET, SOCK_STREAM)
        relay_socket.bind((RELAY_ADD, port_relay))
        relay_socket.listen()
        print("Serveur relais en attente de connexions...")

        while True:
            try:
                client_socket, addr = relay_socket.accept()
                print(f"Connexion acceptée de {addr}")

                # Démarrer un thread pour gérer le client
                client_handler = threading.Thread(target=handle_client, args=(client_socket, addr))
                client_handler.start()
            except Exception as e:
                error_msg = f"Erreur générale lors de l'acceptation: {e}"
                print(error_msg)
                log_message(error_msg)
    except OSError as e:
        error_msg = f"Erreur OS au démarrage du serveur relais: {e}"
        print(error_msg)
        log_message(error_msg)
    except Exception as e:
        error_msg = f"Erreur générale au démarrage du serveur relais: {e}"
        print(error_msg)
        log_message(error_msg)
    finally:
        relay_socket.close()
        print("Serveur relais fermé.")

# ====== Point d'Entrée ======

if __name__ == "__main__":
    start_relay_server()
