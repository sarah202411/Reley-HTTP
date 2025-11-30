                             ##### PROJET 1 ######

Exercice 1:
1.Serveur HTTP:
Ce code représente un serveur HTTP capable de répondre à des requêtes HTTP de type GET en envoyant des fichiers. Il est conçu pour gérer plusieurs clients simultanément en utilisant des threads. Dans la partie qui va suivre, on va expliquer les parties principales de notre code:

a. Importation et configuration :
* socket : utilisé pour créer des connexions réseau.
* Path : utilisé pour manipuler les chemins de fichiers de manière compatible avec différents systèmes d'exploitation.
* threading : pour gérer plusieurs connexions clients simultanément.
* AF_INET : signifie que nous utilisons l'IPv4.
* SOCK_STREAM : signifie que nous utilisons un socket TCP.
* bind(('', serverPort)) : lie le serveur à toutes les interfaces réseau disponibles sur le port 1234.
* listen() : place le socket en mode écoute pour recevoir les connexions entrantes.

b. Gestion des connexions clients :
* clientSocket.recv(2048) : reçoit la requête du client en lisant jusqu'à 2048 octets.
* request.splitlines() : divise la requête en plusieurs lignes pour analyser la méthode HTTP et le chemin.
* method == "GET" : vérifie si la méthode est un GET. C'est la seule méthode prise en charge dans ce code.
* file_path.is_file() : vérifie si le fichier demandé existe.
* clientSocket.sendall() : envoie la réponse HTTP au client, composée de l'en-tête (header) et du corps (body).

Le serveur prend en charge :

- Réponse 200 : si le fichier existe.
- Réponse 404 : si le fichier n'existe pas.
- Réponse 405 : si une autre méthode HTTP est utilisée.

c. Lancer le serveur et accepter les connexions :
* serverSocket.accept() : accepte une connexion entrante.
* threading.Thread(target=handle_client) : pour chaque connexion, un nouveau thread est lancé pour gérer la requête client

2. Serveur relais TCP
Ce code crée un relais TCP qui agit comme un intermédiaire entre le client et le serveur HTTP.

a. Importation et configuration :
* socket : pour gérer les connexions TCP.
* threading : pour gérer plusieurs clients simultanément.
* TARGET_SERVER_IP et TARGET_SERVER_PORT : l'IP et le port du serveur cible auquel ce relais va transmettre les requêtes.
* port_relay et RELAY_ADD : l'adresse IP et le port sur lesquels le relais écoute les connexions du client.

b. Gestion des connexions clients :
* target_socket.connect() : le relais se connecte au serveur cible (dans ce cas, le serveur HTTP).
* client_socket.recv() : reçoit les données du client.
* target_socket.sendall() : transmet la requête du client au serveur HTTP.
* target_socket.recv() : reçoit la réponse du serveur HTTP.
* client_socket.sendall() : transmet la réponse du serveur au client.

c. Démarrer le serveur relais :
* relay_socket.bind() : lie le relais à l'adresse IP et au port spécifiés.
* relay_socket.listen(5) : place le relais en mode écoute pour recevoir les connexions des clients.
* relay_socket.accept() : accepte une connexion entrante du client.
* threading.Thread(target=handle_client) : chaque client est géré dans un nouveau thread.

3. Client HTTP
Ce code représente un client HTTP simple capable d'envoyer des requêtes à un serveur HTTP via le serveur relais.

a. Configuration :
* serverName et serverPort : l'adresse IP et le port du serveur relais.
* clientSocket = socket(AF_INET, SOCK_STREAM) : crée un socket TCP.

b. Connexion au serveur relais et envoi de la requête :
* clientSocket.connect() : établit une connexion au serveur relais.
* request.encode() : encode la requête HTTP en UTF-8 avant de l'envoyer.
* clientSocket.sendall() : envoie la requête au serveur.

c. Réception de la réponse :
* clientSocket.recv() : reçoit la réponse du serveur en morceaux de 2048 octets.
* response.split(b'\r\n\r\n', 1) : sépare les en-têtes HTTP du corps de la réponse.

d. Affichage des résultats :

* Affiche les en-têtes et le corps de la réponse HTTP.

--> Fonctionnement général :
. Serveur HTTP : gère les requêtes GET des clients, répond avec les fichiers demandés ou des messages d'erreur.
. Serveur relais TCP : agit comme un intermédiaire entre le client HTTP et le serveur HTTP, transmettant les requêtes et réponses.
. Client HTTP : envoie une requête HTTP à travers le serveur relais et reçoit la réponse du serveur HTTP.

En utilisant des threads, les deux serveurs (HTTP et relais) peuvent gérer plusieurs clients simultanément, permettant ainsi un fonctionnement parallèle efficace.

.. On a testé le relai avec des programmes client et serveur sur la même machine et sur des machines différentes.
.. On a testé également le relai avec plusieurs clients qui effectuent des requêtes simultanées sur le serveur web.


Exercice 2:
1- Relai cache HTTP:

a/ Serveur cible(serveur HTPP)
1- Importations :

* from socket import *: Importe toutes les fonctions et classes du module socket, permettant de gérer les connexions réseau.
* from pathlib import Path: Importation de la classe Path pour faciliter la gestion des chemins de fichiers.

2- Configuration du Serveur :

* serverPort = 8888: Définit le port sur lequel le serveur écoute.
* serverSocket = socket(AF_INET, SOCK_STREAM): Crée un socket TCP IPv4.
* serverSocket.bind(('', serverPort)): Lie le socket à toutes les interfaces réseau de la machine (adresse vide) sur le port spécifié.
* serverSocket.listen(): Met le serveur en mode écoute pour les connexions entrantes.

3- Gestion des Connexions :

* while True:: Boucle infinie pour accepter les connexions entrantes.
* connectionSocket, address = serverSocket.accept(): Accepte une connexion entrante et retourne un nouveau socket pour communiquer avec le client, ainsi que l'adresse du client.

4- Gestion des Requêtes :

* request = clientSocket.recv(2048).decode(): Lit jusqu'à 2048 octets de données envoyées par le client et les décode en texte.
La requête est divisée en lignes pour analyser la méthode HTTP, le chemin demandé, et d'autres informations.

5- Gestion des Méthodes HTTP :

* Vérifie si la méthode est GET. Si oui, il vérifie si le fichier demandé existe. Si le fichier existe, il lit le contenu et crée une réponse 200 OK. Sinon, il renvoie une réponse 404 Not Found.

6- Envoi de la Réponse :

* L'en-tête HTTP est construit avec le statut, le type de contenu, et la longueur du corps. Il est envoyé au client avec le corps de la réponse.

7- Gestion des Erreurs :

Si une exception est levée, le serveur envoie une réponse Error au client.


b/ Serveur relai

1- Importations et Configuration :

* Similaire au serveur cible, avec des importations pour la gestion des sockets et des chemins de fichiers.
* TARGET_SERVER_IP et TARGET_SERVER_PORT définissent l'adresse du serveur cible que le relais doit utiliser.
* CACHE_DIR crée un dossier pour stocker les réponses mises en cache.

2- Démarrage du Serveur Relais :

* relay_socket.bind((RELAY_ADD, port_relay)): Lie le socket relais à l'adresse locale sur le port 8887.
* relay_socket.listen(): Met le serveur relais en mode écoute.

3- Fonction get_cache_file_path :

* Prend la requête et crée un nom de fichier unique en remplaçant les / et les espaces par des underscores, et en ajoutant l'extension .html.

4- Gestion des Connexions Client :

* handle_client(client_socket): Cette fonction gère chaque connexion client. Elle crée un socket pour se connecter au serveur cible.
* La connexion au serveur cible est établie avec target_socket.connect().

5- Traitement des Requêtes :

* Les données reçues du client sont traitées. Si le cache contient la réponse, elle est lue et envoyée au client.
* Si la réponse n'est pas dans le cache, les données sont envoyées au serveur cible.

6- Gestion des Réponses :

* Après avoir reçu la réponse du serveur cible, elle est envoyée au client et stockée dans le cache si le code de statut est 200 (OK).

7- Gestion des Erreurs et Fermeture :

* Les exceptions sont gérées et le socket client est fermé à la fin de la communication.

c/ Client:

1- Configuration du Client :

* Définit l'adresse et le port du serveur relais (localhost sur le port 8887).

2- Connexion au Serveur Relais :

* clientSocket.connect((serverName, serverPort)): Établit une connexion avec le serveur relais.

3- Envoi de la Requête :

* La requête HTTP est construite avec la méthode GET, spécifiant le fichier à demander et les en-têtes nécessaires.

4- Réception de la Réponse :

* Une boucle reçoit les données du serveur en morceaux de 2048 octets jusqu'à ce qu'aucune donnée ne soit reçue.
* Les données sont concaténées dans response.

5- Traitement de la Réponse :

* La réponse est divisée en en-têtes et en corps en utilisant split(b'\r\n\r\n', 1).
* Les en-têtes et le corps sont affichés sur la console.

6- Gestion des Erreurs :

* Différentes exceptions sont gérées, telles que des erreurs de résolution d'adresse et des erreurs d'OS.

7- Fermeture du Socket :

* Le socket est fermé à la fin de la communication pour libérer les ressources.

--> Fonctionnement Global
Le système fonctionne comme suit :

1. Client : Le client envoie une requête HTTP au serveur relais pour obtenir un fichier HTML.

2. Serveur Relais : Le serveur relais :

.Vérifie si la réponse est dans le cache.
..Si oui, il renvoie la réponse mise en cache.
...Si non, il envoie la requête au serveur cible, récupère la réponse, renvoie la réponse au client, et met en cache la réponse pour les futures requêtes.
...Le Serveur cache stock que les messages 200 OK et IGNIORE les autres (403 forbidden) ( en cas de changement de l'état du site par le serveur censeur(devient accéssible ))

3. Serveur Cible : Le serveur cible traite les requêtes HTTP, lit les fichiers HTML depuis le système de fichiers, et renvoie les réponses appropriées au serveur relais.


2- Relai sniffeur :

a/ Serveur cible

1- configuration du serveur:

* socket: Importation du module socket pour créer un serveur TCP.
* port: Le port d'écoute est défini sur 8888.
* socket: Création d'un socket TCP (SOCK_STREAM).
* bind: Lier le socket à toutes les interfaces réseau.
* listen: Le serveur écoute les connexions entrantes.

2. Gestion des clients

* La fonction handle_client est responsable de la communication avec un client.
* recv: Attend de recevoir des données du client et les décode.
* request_lines: La requête est divisée en lignes pour une meilleure manipulation.
* request_line: La première ligne de la requête est extraite, contenant la méthode HTTP, le chemin de la ressource, et la version.

3. Traitement des requêtes

* file_path: Le chemin du fichier demandé est construit.
* GET: Si la méthode est GET, le serveur essaie de lire le fichier correspondant.
* statut: Les codes de statut HTTP (200, 404) sont définis selon le succès de la requête.

4. Construction de la réponse

* header: L'en-tête de la réponse est construit avec les informations de statut, type de contenu et longueur.
* sendall: La réponse complète est envoyée au client.

5. Gestion des exceptions

* try-except: Gestion des erreurs pour éviter que le serveur ne plante en cas de problème.
* finally: Assure la fermeture du socket client.

6. Boucle d'acceptation des connexions

* accept: Attend et accepte une connexion entrante.
* threading: Un nouveau thread est créé pour gérer chaque client.

b/  Client HTTP
Le client est configuré pour se connecter au serveur HTTP et demander des fichiers.

* connect: Se connecte au serveur.
* request: Demande l'utilisateur pour le nom du fichier.
* sendall: Envoie la requête au serveur.
* recv: Réception de la réponse.

c/ Relai sniffeur

Un relais sniffeur est un type de serveur qui écoute les paquets de données transitant entre un client et un serveur, en les enregistrant ou en les modifiant avant de les retransmettre. Ce mécanisme est souvent utilisé pour surveiller le trafic réseau ou pour déboguer des communications.

1- Configuration du relais

Le relais est configuré pour écouter les connexions entrantes d'un client et les transmettre à un serveur de destination. Voici les principales étapes :

* Création des sockets :
Un socket est créé pour écouter les connexions du client.
Un autre socket est utilisé pour se connecter au serveur de destination.

2- Traitement des connexions
Le relais accepte les connexions entrantes et établit une connexion avec le serveur de destination.
* accept : Accepte la connexion d'un client et affiche l'adresse du client.
* connect : Établit une connexion avec le serveur de destination.

3- Sniffing et retransmission
Le relais intercepte les paquets envoyés par le client, les affiche pour le sniffer, puis les retransmet au serveur de destination. Il fait de même pour les réponses du serveur en les renvoyant au client.

* relay_data : Cette fonction gère la transmission des données entre le client et le serveur. Elle utilise des sockets source et destination.
* recv : Lit les données entrantes.
* sendall : Transmet les données au serveur.
* threads : Utilisation de threads pour gérer la communication dans les deux sens.

d/ Log

le log dans le contexte du relais sniffeur est crucial pour surveiller et enregistrer le trafic réseau qui passe par le relais. Il permet de comprendre les données qui transitent entre le client et le serveur, offrant une visibilité sur les communications, ce qui est essentiel pour des fins de débogage, d'analyse de sécurité ou d'audit.

* Recherche par URI:
Cette fonction parcourt le fichier de log et recherche toutes les requêtes correspondant à une URI donnée. Elle affiche non seulement la requête, mais également les réponses associées. Cela permet de tracer les interactions pour une URI spécifique.

* Recherche par IP:
Semblable à search_by_uri, cette fonction recherche toutes les URIs demandées par une adresse IP spécifique. Cela peut être utile pour identifier des comportements suspects ou des abus.

* Affichage du log:
Cette fonction permet d'afficher l'intégralité du fichier de log, ce qui est utile pour une vue d'ensemble de toutes les communications gérées par le sniffer.

* Affichage des IP Bloqués :
Nous avons ajouté cette option pour compléter le relai Censeur, ce qui permet d'accéder au fichier 'blocked_ips' afin d'afficher les adresses IP bloquées.


3- Relai censeur :
Le serveur relais agit comme un intermédiaire entre les clients et un serveur cible. Il reçoit des requêtes HTTP des clients, les transmet au serveur cible, puis renvoie les réponses des serveurs aux clients. En plus, il implémente un filtrage pour bloquer l'accès à certains sites.

* Configuration Initiale:
configuration des informations nécessaires pour établir les connexions avec le serveur cible et le port sur lequel le relais écoutera.

* Chargement des Sites Bloqués :
Cette fonction lit un fichier de texte contenant des sites web interdits. Chaque site listé sera bloqué lorsque des requêtes tenteront d'y accéder.

* Journalisation des Tentatives d'Accès Bloquées :

Lorsqu'un utilisateur tente d'accéder à un site bloqué, le serveur enregistre l'adresse IP, l'URI et un horodatage dans un fichier blocked_ips.txt. Cela permet de suivre les tentatives d'accès.

* Gestion des Connexions Client
Cette fonction s'occupe de chaque client connecté :

. Recevoir les données : Le serveur écoute les requêtes HTTP envoyées par le client.
. Analyse de la requête : Il vérifie si l'URI demandée figure dans la liste des sites bloqués.
. Bloquer l'accès : Si l'URI est bloquée, il envoie un message d'erreur "403 Forbidden" au client et enregistre l'incident.
. Transmission aux Serveurs Cibles : Si l'URI est permise, il établit une connexion avec le serveur cible, envoie la requête, puis renvoie la réponse du serveur au client.

* Lancement du Serveur Relais :
Cette fonction initialise le serveur relais, écoute les connexions entrantes et crée un thread pour chaque client qui se connecte. Cela permet de gérer plusieurs connexions simultanément.

4- Les TESTS:

A- Teste des relais réalisés individuellement :

A.1- Relai cache HTTP 
Premier Test : Création du cache
-Au démarrage, le relai se connecte au serveur cible et se met en attente de connexions des clients.
-Dès qu'un client se connecte, le relais reçoit une requête HTTP de type GET. Étant la première connexion, le relais crée un dossier nommé "CACHE" pour stocker les réponses.
-Le relais transmet la requête HTTP reçue au serveur cible.
-Après avoir envoyé la requête, le relais reçoit la réponse du serveur. 
-Il vérifie le code de si le code de statut est 200 OK, il enregistre la réponse dans le dossier "CACHE" en format "HTML".
-Le relais retransmet la réponse au client et reste en écoute pour d'autres connexions.

Note: lorsque le Client est un serveur web: il se connecte en tappent : " http://AdresseIpNextRelai:PortNextRelai/NomDuFichier.html"

Deuxième Test : Utilisation du Cache
-Lors de ce test, le relais répond à une nouvelle requête GET du client en transmettant directement la réponse depuis son cache, sans avoir besoin de consulter le serveur. Cela démontre que le cache fonctionne correctement, permettant des réponses plus rapides pour des requêtes identiques.
***Nous avons réaliser un test entre clients de la meme machines et differentes machines***

A.2- Relai sniffeur HTTP:
- Au démarrage, le relai se connecte au serveur cible et au client.
- Le relai sniffeur HTTP créé un fichier "http_sniffer_log"
- Dès qu'un client envoie une requete ,le sniffeur envoie au serveur la requet puis la réponse au client,
- Les requetes sont enregistrer dans le fichier crée avec  Date/Heure/ addresse IP du client / le fichier demandé et la réponse du serveur 

***Nous avons réaliser un test entre clients de la meme machines et differentes machines***

A.3- Relai censeur HTTP:
- Nous avons crée un fichier "blocked_sites" avec la liste des sites bloqués (dans notre cas test.html)
- Au démarrage, le relai se connecte au serveur cible et au client.
- Le relai Censeur HTTP créé un fichier "blocked_ips"
- Le relai Censeur HTTP lit le contenu fichier "blocked_sites"
- Il bloque l'accée au client au serveur en affichant le message INTERDIT (pour Le client web)
- De plus, le relais enregistre l'adresse IP du client qui a tenté d'accéder au site bloqué dans le fichier "blocked_ips", en y incluant la date et l'heure de l'incident.

***Nous avons réaliser un test entre clients de la meme machines et differentes machines***

B-Teste des relais réalisés avec enchainement:
- Pour des meilleurs résultats nous avons décidé de mettre en place l'enchainement suivant :
Client --> Relai sniffeur HTTP--> Relai cache HTTP --> Relai censeur HTTP ---> Serveur
- Le choix de cet ordre est fait pour ces raisons:
* Relai cache HTTP : doit etre prés du client pour éviter le dérangement des autres relai si déja le relai est disponible dans le cache.
* Relai sniffeur HTTP : doit etre avant relai cache car si le Relai cache a déja le fichier chez lui , le Sniffeur ne detecte pas son passage.
Avec cette configuration, tous les tests ont été effectués avec succès (comme expliqué ci-dessus) sur l'ensemble des relais.
***Nous avons réaliser un test entre clients de la meme machines et differentes machines***


C-Teste de l'enchainement des relais fait que plusieurs relais sont clients d’un autre relai.:
- Pour ce test on a choisie de changer l'enchainement pour une meilleure interpretation:
Client 1 -->Relai cache HTTP 1-->  Relai sniffeur HTTP 1 --> Relai censeur HTTP 1 ---> Serveur 1	
Client 2 -->Relai cache HTTP 2-->  Relai sniffeur HTTP 1 --> Relai censeur HTTP 1 ---> Serveur 1
Dans ce scénario, deux clients distincts, chacun utilisant un relais cache différent, se connectent au même Relai Sniffeur HTTP, qui est lui-même connecté au Relai Censeur HTTP et au Serveur 1.
( Relai cache 2 modifie l'adresse et le port destination selon le Relai sniffeur HTTP 1) 


Résultats:
- Chaque client dispose de son propre cache, permettant de stocker les réponses des requêtes envoyées.
- Le passage des deux clients a été stocké dans "http_sniffer_log" du Relai sniffeur HTTP 1 
- Le Relai censeur HTTP 1 bloque le passage pour les deux clients au site interdit.

***Nous avons réaliser un test entre clients de differentes machines***
