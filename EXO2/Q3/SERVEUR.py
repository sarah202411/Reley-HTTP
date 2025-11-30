from socket import *
from pathlib import Path
import threading

# Configuration du serveur
serverPort = 1234
serverSocket = socket(AF_INET, SOCK_STREAM)  # Crée un socket TCP
serverSocket.bind(('', serverPort))  # Lier le socket à toutes les interfaces sur le port spécifié
serverSocket.listen()  # Met le serveur en mode écoute pour les connexions entrantes


print('Serveur prêt sur le port', serverPort)

def handle_client(clientSocket):
    """Gère la communication avec un client."""
    try:
        # Réception de la requête du client
        request = clientSocket.recv(2048).decode()  # Lit jusqu'à 2048 octets de données
        print(f"Requête reçue:\n{request}")

        if not request:
            print("Aucune requête reçue. Fermeture de la connexion.")
            return  # Si aucune requête n'est reçue, on sort de la fonction

        request_lines = request.splitlines()  # Divise la requête en lignes
        if not request_lines or len(request_lines) < 1:
            print("Requête invalide.")
            return  # Si la requête est invalide, on sort de la fonction

        request_line = request_lines[0]  # Prend la première ligne de la requête
        method, path, _ = request_line.split()  # Extrait la méthode, le chemin, et la version HTTP

        # Normaliser le chemin de fichier
        file_path = Path('.') / path.strip('/')  # Crée un chemin absolu à partir du chemin demandé

        print(f"Chemin du fichier demandé : {file_path}")

        # Gestion de la méthode GET
        if method == "GET":
            if file_path.is_file():  # Vérifie si le fichier demandé existe
                with open(file_path, 'rb') as file:  # Ouvre le fichier en mode binaire
                    response_body = file.read()  # Lit le contenu du fichier
                    
                status_code = '200 OK'  # Code de statut pour succès
                content_type = 'text/html; charset=utf-8'  # Type de contenu
                print("Fichier trouvé et lu avec succès.")
            else:
                response_body = b'404 Not Found'  # Corps de la réponse pour fichier non trouvé
                status_code = '404 Not Found'  # Code de statut pour non trouvé
                content_type = 'text/plain; charset=utf-8'  # Type de contenu
                print("Fichier non trouvé.")
        else:
            response_body = b'405 Method Not Allowed'  # Corps de la réponse pour méthode non autorisée
            status_code = '405 Method Not Allowed'  # Code de statut pour méthode non autorisée
            content_type = 'text/plain; charset=utf-8'  # Type de contenu
            print("Méthode non autorisée.")
        
        # Construction de l'en-tête de réponse
        response_header = f'HTTP/1.1 {status_code}\r\n'  # En-tête avec le code de statut
        response_header += f'Content-Type: {content_type}\r\n'  # En-tête avec le type de contenu
        response_header += 'Content-Length: {}\r\n'.format(len(response_body))  # En-tête avec la longueur du contenu
        response_header += 'Connection: close\r\n'  # Indique que la connexion doit être fermée après la réponse
        response_header += '\r\n'  # Ligne vide pour séparer les en-têtes du corps

        # Envoie de la réponse au client
        clientSocket.sendall(response_header.encode('utf-8') + response_body)
        print("Réponse envoyée au client.")

    except Exception as e:
        print(f"Erreur lors du traitement de la requête : {e}")  # En cas d'erreur, affiche le message d'erreur
        clientSocket.sendall(b"HTTP/1.1 500 Internal Server Error\r\nContent-Type: text/plain\r\n\r\nErreur interne du serveur")
        
    finally:
        clientSocket.close()  # Ferme le socket client
        print("Connexion avec le client fermée.")

while True:
    try:
        # Attente d'une connexion entrante
        connectionSocket, address = serverSocket.accept()  # Accepte la connexion d'un client
        print(f"Connexion établie avec: {address}")  # Affiche l'adresse du client connecté
        # Démarre un nouveau thread pour gérer la communication avec le client
        threading.Thread(target=handle_client, args=(connectionSocket,)).start()

    except Exception as e:
        print(f"Erreur lors de l'acceptation de la connexion : {e}")  # Affiche une erreur si l'acceptation échoue
