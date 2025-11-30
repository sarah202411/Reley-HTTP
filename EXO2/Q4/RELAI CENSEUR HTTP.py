from socket import *
import threading
from datetime import datetime

# Adresse IP et port du serveur cible
TARGET_SERVER_IP = 'localhost'  
TARGET_SERVER_PORT = 1234            
port_relay = 8888                    
RELAY_ADD = 'localhost'           

# Chargement des sites interdits depuis un fichier
def load_blocked_sites(filename):
    """Charge les sites bloqués depuis le fichier donné."""
    try:
        with open(filename, 'r') as file:
            blocked_sites = [line.strip() for line in file if line.strip()]
        return blocked_sites
    except FileNotFoundError:
        print(f"Le fichier des sites bloqués {filename} n'a pas été trouvé.")
        return []

# Fonction pour enregistrer les adresses IP bloquées
def log_blocked_ip(ip, uri):
    """Enregistre l'adresse IP, l'URI bloquée, et la date/heure dans un fichier."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open('blocked_ips.txt', 'a') as file:
        file.write(f"{timestamp} - {ip} a tenté d'accéder au site bloqué {uri}\n")

BLOCKED_SITES = load_blocked_sites('blocked_sites.txt')

def handle_client(client_socket):
    """Gérer la connexion d'un client."""
    try:
        while True:
            client_data = client_socket.recv(2048)
            if not client_data:
                print("Aucune donnée reçue, fermeture de la connexion.")
                break

            print(f"Données reçues du client : {client_data.decode()}")

            request_line = client_data.decode().splitlines()[0]
            method, uri, _ = request_line.split()

            # Vérifiez si l'URI est dans la liste des sites interdits
            if any(blocked_site in uri for blocked_site in BLOCKED_SITES):
                # Si l'URI est interdite, envoyer un message "Interdit"
                response_body = "Interdit"
                response_headers = (
                    "HTTP/1.1 403 Forbidden\r\n"
                    "Content-Type: text/plain\r\n"
                    f"Content-Length: {len(response_body)}\r\n"
                    "\r\n"
                )
                client_socket.sendall(response_headers.encode("utf-8") + response_body.encode("utf-8"))

                # Enregistrer l'IP du client dans le fichier avec l'URI bloquée
                client_ip = client_socket.getpeername()[0]
                log_blocked_ip(client_ip, uri)
                print(f"{client_ip} a tenté d'accéder au site bloqué {uri}")
                return  # Fin de la gestion du client pour les sites bloqués

            # Si l'URI n'est pas interdite, traiter normalement
            with socket(AF_INET, SOCK_STREAM) as target_socket:
                try:
                    
                    target_socket.connect((TARGET_SERVER_IP, TARGET_SERVER_PORT))
                    target_socket.sendall(client_data)
                    print(f"Données envoyées au serveur cible : {client_data.decode()}")

                    # Recevoir la réponse du serveur cible
                    response_body = b""
                    while True:
                        server_response = target_socket.recv(2048)
                        if not server_response:
                            break
                        response_body += server_response

                    client_socket.sendall(response_body)
                    print(f"Réponse du serveur cible envoyée au client")
                except socket.gaierror as e:
                    print(f"Erreur de résolution de l'adresse : {e}")
                   
                except OSError as e:
                    print(f"Erreur lors de la connexion au serveur cible : {e}")
                  
                except Exception as e:
                    print(f"Erreur lors de la gestion de la connexion : {e}")
                 

    except Exception as e:
        print(f"Erreur lors de la gestion de la connexion : {e}")
        c
    finally:
        client_socket.close()
        print("Connexion client fermée.")

def start_relay_server():
    """Démarrer le serveur relais."""
    relay_socket = socket(AF_INET, SOCK_STREAM)
    try:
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
                print(f"Erreur lors de l'acceptation de la connexion : {e}")
    except OSError as e:
        print(f"Erreur lors du binding du socket : {e}")

if __name__ == "__main__":
    start_relay_server()
