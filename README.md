## Commande à réaliser pour activer l'environnement et exécuter le code


### Lancer un environemment :
> python -m venv proj

Activer l'environnement 
Sous Windows:  
> ./proj/Scripts/activate  

Sous Linux/Mac:

>source ./proj/bin/activate

### Installer les dépendances :
> pip install -r requirements.txt  

Si erreur de la commande faire :  

> pip install igraph pycairo  
> 
ou
> pip install igraph cairocffi


### Exécuter le code :  
> python implementation.py

