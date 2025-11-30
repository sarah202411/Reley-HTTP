from socket import *

# Configuration du client
serverName = 'localhost'
serverPort = 8886

clientSocket = socket(AF_INET, SOCK_STREAM)

try:
    clientSocket.settimeout(10) 
    clientSocket.connect((serverName, serverPort))
    # Demande de l'utilisateur pour le nom du fichier
    request = input("Nom du fichier à demander (.html) : ")    
    request = f"GET /{request} HTTP/1.1\r\nHost: {serverName}\r\nConnection: close\r\n\r\n"  # Correction de l'en-tête Host
    clientSocket.sendall(request.encode('utf-8'))

    # Réception de la réponse
    response = b""
    while True:
        part = clientSocket.recv(2048)
        if not part:
            break
        response += part

    # Séparation des en-têtes et du corps
  
        header, body = response.split(b'\r\n\r\n', 1)
        
        # Affichage de la réponse
   
        print(header.decode('utf-8'))  # Décodage avec gestion des erreurs  
        print(body.decode('utf-8'))  # Décodage avec gestion des erreurs
        break
  


except gaierror:
    print("Erreur de résolution de l'adresse.")
except OSError as e:
    print("Erreur d'OS :", e)
except Exception as e:
    print("Une erreur s'est produite :", e)
except timeout:
    print("délai Timeaout atteint .")
finally:
    clientSocket.close()  # Assurer que le socket est fermé
    
    


