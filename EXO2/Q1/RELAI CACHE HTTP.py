from socket import *
import threading
from pathlib import Path

# Adresse IP et port du serveur cible
TARGET_SERVER_IP = 'localhost' 
TARGET_SERVER_PORT = 1234
port_relay = 8887
RELAY_ADD = 'localhost' 

# Dossier de cache pour stocker les réponses
CACHE_DIR = Path('cache')
CACHE_DIR.mkdir(exist_ok=True)  # Crée le dossier si nécessaire


def get_cache_file_path(request):
    """Retourne le chemin du fichier de cache basé sur la requête."""
    filename = request.replace(b'/', b'_').replace(b' ', b'_').decode() + '.cache'
    return CACHE_DIR / filename  # Utilise Path pour construire le chemin

def handle_client(client_socket, client_address):
    """Gérer la connexion d'un client."""
    with socket(AF_INET, SOCK_STREAM) as target_socket:
        try:
            # Connexion au serveur cible
            target_socket.connect((TARGET_SERVER_IP, TARGET_SERVER_PORT))
            print(f"Connecté au serveur cible pour le client {client_address}.")

            while True:
                # Recevoir les données du client
                client_data = client_socket.recv(2048)
                if not client_data:
                    print(f"Aucune donnée reçue de {client_address}, fermeture de la connexion.")
                    break  # Fin de la connexion si aucune donnée

                # Modifier la requête si le chemin est "/"
                if b"GET / HTTP/1.1" in client_data:
                    client_data = client_data.replace(b"GET / HTTP/1.1", b"GET /index.html HTTP/1.1")
                    print(f"Requête modifiée pour {client_address} : GET /index.html HTTP/1.1")

                # Vérifier le cache
                cache_file_path = get_cache_file_path(client_data.split(b'\r\n')[0])
                if cache_file_path.exists():
                    with cache_file_path.open('rb') as cache_file:
                        cached_response = cache_file.read()
                    client_socket.sendall(cached_response)
                    print(f"Réponse envoyée au client depuis le cache")
                else:
                    # Transmettre les données au serveur cible
                    target_socket.sendall(client_data)
                    print(f"Données envoyées au serveur cible")

                    # Recevoir la réponse du serveur cible
                    server_response = target_socket.recv(2048)
                    if not server_response:
                        print("Aucune réponse reçue du serveur cible.")
                        break

                    # Analyser la réponse pour vérifier le code de statut
                    response_lines = server_response.split(b'\r\n')
                    status_line = response_lines[0]  # La première ligne contient le code de statut
                    try:
                        status_code = status_line.split(b' ')[1]  # Le code de statut est le deuxième élément
                    except IndexError:
                        status_code = b'000'  # Code de statut par défaut en cas d'erreur

                    # Transmettre la réponse au client
                    client_socket.sendall(server_response)  # Envoyer la réponse du serveur cible au client
                    print(f"Réponse du serveur cible envoyée au client, code de statut : {status_code.decode()}")

                    # Sauvegarder la réponse dans le cache seulement si c'est un code 200
                    if status_code == b'200':
                        with cache_file_path.open('wb') as cache_file:
                            cache_file.write(server_response)
                            print(f"Réponse sauvegardée dans le cache : {cache_file_path}")
                    else:
                        print(f"Réponse non sauvegardée dans le cache, code de statut : {status_code.decode()}")

      
        except socket.gaierror as e:
            print(f"Erreur de résolution de l'adresse pour {client_address} : {e}")
        except OSError as e:
            print(f"Erreur lors de la connexion au serveur cible pour {client_address} : {e}")
        except Exception as e:
            print(f"Erreur inattendue lors de la gestion de la connexion pour {client_address} : {e}")
        finally:
            client_socket.close()
            print(f"Connexion client fermée pour {client_address}.")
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
        
                # Créer un nouveau thread pour gérer le client
                client_handler = threading.Thread(target=handle_client, args=(client_socket, addr))
                client_handler.daemon = True  # Permet de fermer les threads lors de l'arrêt du serveur
                client_handler.start()
            except Exception as e:
                error_msg = f"Erreur générale lors de l'acceptation: {e}"
                print(error_msg)
               
    except OSError as e:
        error_msg = f"Erreur OS au démarrage du serveur relais: {e}"
        print(error_msg)

    except Exception as e:
        error_msg = f"Erreur générale au démarrage du serveur relais: {e}"
        print(error_msg)

    finally:
        relay_socket.close()
        print("Serveur relais fermé.")

# ====== Point d'Entrée ======

if __name__ == "__main__":
    start_relay_server()
