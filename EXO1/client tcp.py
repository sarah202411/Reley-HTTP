from socket import *
from datetime import datetime, timedelta
import time  

# Adresse IP et port du serveur relais
adresse_relay = '192.168.17.212'  
port_relay = 8888

while True:
    try:
        # Créer une connexion TCP au serveur relais
        clientSocket = socket(AF_INET, SOCK_STREAM)
        clientSocket.connect((adresse_relay, port_relay))

        # Envoyer une requête au serveur relais
        request = "GET TIME"
        clientSocket.sendall(request.encode())

        # Recevoir la réponse du serveur
        serverTimeStr = clientSocket.recv(2048).decode('utf-8')

        # Convertir l'heure reçue en objet datetime
        serverTime = datetime.strptime(serverTimeStr, "Heure du serveur : %H:%M:%S").time()

        # Combiner l'heure du serveur avec la date locale actuelle pour obtenir un objet datetime complet
        now = datetime.now()
        serverDateTime = datetime.combine(now.date(), serverTime)

        # Temps juste après avoir reçu la réponse 
        localTime = datetime.now()

        # Calculer la différence d'horloge entre l'heure locale et l'heure du serveur en secondes
        timeDifference = (localTime - serverDateTime).total_seconds()

        # Affichage
        print("Heure du serveur :", serverDateTime.strftime("%H:%M:%S"))
        print("Heure locale :", localTime.strftime("%H:%M:%S"))
        print(f"Différence d'horloge : {timeDifference:.2f} secondes")

    except Exception as e:
        print(f"Erreur lors de la connexion : {e}")
    
    finally:
        # Fermer la connexion 
        clientSocket.close()

    time.sleep(5)  # Attendre 5 secondes avant la prochaine requête
