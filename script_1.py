# Lecture du fichier Json contenant les information des employé par entreprise dans la variable data
import json
try:
    with open("employe_data.json", "r", encoding="utf-8") as fichier:
        data = json.load(fichier)
except FileNotFoundError:
    print("ok")
else:
    print("")

# Traitement et affichage de la liste trié 

pour_moyenne=0
compteur=0
for company,liste in data.items():
        
        print(f"|=======================================================================================================|\n|{company:^103}|\n|=======================================================================================================|")
        print(f'| Prénom |     Travail     | Argent par heure | Heures par semaine | Heures contrat | Salaires mensuels |\n|--------|-----------------|------------------|--------------------|----------------|-------------------|')  
        pour_plus_grand=[]
        pour_plus_petit=[]
        # calcul du salaire mensuel des employé
        for salarie in liste:
            salaire_mensuel=salarie['hrate'] * salarie['whrate']
            if salarie['hrate']> salarie['chours']:
                salaire_mensuel+=(salarie['hrate']*1.5)* (salarie['whrate']-salarie['chours'])
            
            # calcul de la moyenne des salaire 
            pour_moyenne+=salaire_mensuel
            salaire_mensuel*=4
            compteur+=1 

            # Affichage de la liste trié   
            print(f"|{salarie['name']:<7} | {salarie['job']:<15} | {salarie['hrate']:^16} | {salarie['whrate']:^18} | {salarie['chours']:^14} | {f"{int(salaire_mensuel):^17}"}€|") 
            
            # salaire le plus petit
            pour_plus_petit.append(int(salaire_mensuel))
            if len(pour_plus_petit) !=2:
                continue
            else:
                if pour_plus_petit[0]>pour_plus_petit[1]:
                     pour_plus_petit.pop(0)
                else:
                     pour_plus_petit.pop(1)

            # salaire le plus grand
            pour_plus_grand.append(int(salaire_mensuel))
            if len(pour_plus_grand) !=2:
                continue
            else:
                if pour_plus_grand[0]<pour_plus_grand[1]:
                     pour_plus_grand.pop(0)
                else:
                     pour_plus_grand.pop(1)
 
        print(f"""
|=======================================================================================================|
|{"|autres statistiques|":^103}|
|-------------------------------------------------------------------------------------------------------|
|{f"moyennes des salaires: {int(pour_moyenne/compteur)}€":<103}|
|{f"salaire le plus petit: {pour_plus_petit[0]}€":<103}|
|{f"salaire le plus grand: {pour_plus_grand[0]}€":<103}|
|{" ":<103}|
|=======================================================================================================|
      """)
