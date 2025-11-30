from pathlib import Path

# Chemin du fichier de log pour archiver les URI et les réponses
LOG_FILE = Path("http_sniffer_log.txt")
BLOCKED_IPS_FILE = Path("blocked_ips.txt")

def load_blocked_ips():
    """Charge les adresses IP bloquées depuis le fichier."""
    if not BLOCKED_IPS_FILE.exists():
        print(f"Le fichier des IP bloquées {BLOCKED_IPS_FILE} n'existe pas.")
        return set()  # Retourne un ensemble vide si le fichier n'existe pas
    
    with BLOCKED_IPS_FILE.open("r") as f:
        blocked_ips = {line.strip() for line in f if line.strip()}  # Crée un ensemble d'adresses IP
    return blocked_ips

def search_by_uri(uri):
    """Recherche dans le fichier de log toutes les adresses IP qui ont demandé une URI spécifique et affiche les détails."""
    if not LOG_FILE.exists():
        print(f"Le fichier de log {LOG_FILE} n'existe pas.")
        return

    try:
        with LOG_FILE.open("r") as log_file:
            print(f"Recherche des clients ayant accédé à l'URI : {uri}\n")
            found = False  # Flag pour vérifier si l'URI est trouvée
            display_details = False  
            for line in log_file:
                # Si l'URI est trouvée, commencer à afficher les lignes suivantes
                if f"a demandé l'URI: {uri}" in line:
                    print(line.strip())
                    found = True
                    display_details = True  # Commence à afficher les détails suivants
                
                # Si une nouvelle demande d'URI commence, arrêtez d'afficher les détails
                elif "a demandé l'URI:" in line:
                    display_details = False
                
                # Si l'URI a été trouvée, affichez toutes les lignes suivantes
                if display_details:
                    print(line.strip())
            
            if not found:
                print(f"Aucun client n'a accédé à l'URI : {uri}")

    except Exception as e:
        print(f"Erreur lors de la lecture du fichier de log : {e}")

def search_by_ip(ip):
    """Recherche dans le fichier de log toutes les URIs demandées par une adresse IP spécifique et affiche les détails."""
    if not LOG_FILE.exists():
        print(f"Le fichier de log {LOG_FILE} n'existe pas.")
        return
    
    try:
        with LOG_FILE.open("r") as log_file:
            print(f"Recherche des URIs demandées par le client : {ip}\n")
            found = False  # Flag pour vérifier si l'IP est trouvée
            display_details = False  # Flag pour afficher les détails suivants
            for line in log_file:
                # Si l'adresse IP est trouvée, commencez à afficher les lignes suivantes
                if f"Client {ip} a demandé l'URI:" in line:
                    print(line.strip())
                    found = True
                    display_details = True  # Commence à afficher les détails suivants
                
                # Si une nouvelle demande d'URI commence, arrêtez d'afficher les détails
                elif "a demandé l'URI:" in line:
                    display_details = False
                
                # Si l'IP a été trouvée, affichez toutes les lignes suivantes
                if display_details:
                    print(line.strip())
            
            if not found:
                print(f"Aucune URI trouvée pour le client : {ip}")

    except Exception as e:
        print(f"Erreur lors de la lecture du fichier de log : {e}")

def display_log():
    """Afficher tout le contenu du fichier de log."""
    if not LOG_FILE.exists():
        print(f"Le fichier de log {LOG_FILE} n'existe pas.")
        return
    
    try:
        with LOG_FILE.open("r") as log_file:
            print(f"Contenu du fichier de log : {LOG_FILE} \n")
            print(log_file.read())
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier de log : {e}")

def display_blocked_ips():
    """Afficher toutes les adresses IP bloquées."""
    blocked_ips = load_blocked_ips()  # Charger les IP bloquées
    if blocked_ips:
        print("Adresses IP bloquées :")
        for ip in blocked_ips:
            print(ip)
    else:
        print("Aucune adresse IP bloquée.")

def main():
    # Exécution du programme principal
    while True:
        print("\nOptions :")
        print("1. Rechercher par URI")
        print("2. Rechercher par IP")
        print("3. Afficher le log")
        print("4. Afficher les adresses IP bloquées")
        print("5. Quitter")
        
        choice = input("Choisissez une option (1-5): ")
        
        if choice == '1':
            uri = input("Entrez l'URI à rechercher (exemple : /index.html): ")
            search_by_uri(uri)
        elif choice == '2':
            ip = input("Entrez l'IP à rechercher : ")
            search_by_ip(ip)
        elif choice == '3':
            display_log()
        elif choice == '4':
            display_blocked_ips()
        elif choice == '5':
            print("Fermeture du programme.")
            break
        else:
            print("Choix invalide, veuillez réessayer.")

if __name__ == "__main__":
    main()
