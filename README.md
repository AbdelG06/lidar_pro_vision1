# 🚀 LIDAR VISION PRO AI

Une application moderne de vision artificielle utilisant la caméra de votre ordinateur et l'intelligence artificielle YOLOv8 pour détecter, identifier et visualiser des objets en temps réel.

---

# 📷 Présentation

LIDAR VISION PRO AI remplace le concept traditionnel du LiDAR physique par :

- Une caméra webcam
- Une IA de détection d'objets (YOLOv8m)
- Un radar 2D simulé
- Une interface graphique professionnelle

L'application détecte automatiquement :

✅ Personnes

✅ Téléphones

✅ Bouteilles

✅ Claviers

✅ Souris

✅ Écrans

✅ Ordinateurs portables

✅ Chaises

✅ Livres

✅ Sacs

✅ Tasses

✅ Et des dizaines d'autres objets

---

# 🎯 Objectif

L'objectif du projet est de fournir une démonstration moderne :

- Vision artificielle
- Détection d'objets
- Interface temps réel
- Radar simulé
- Intelligence artificielle embarquée

sans nécessiter :

❌ ROS

❌ RPLidar

❌ Capteur LiDAR

❌ Matériel spécifique

---

# 🏗 Architecture

```text
Webcam
   │
   ▼
OpenCV
   │
   ▼
YOLOv8m
   │
   ▼
Détection d'objets
   │
   ▼
Radar 2D
   │
   ▼
Interface PyQt6

🖥 Interface
L'application contient :
Vue webcam
Affichage vidéo en direct avec :

Cadres de détection
Nom des objets
Score de confiance

Radar 2D
Représentation visuelle des objets détectés :

Position horizontale
Distance estimée
Mise à jour temps réel


Tableau de bord
Informations système :

Nombre d'objets détectés
Nombre de points radar
Distance maximale
Modèle IA utilisé


📋 Prérequis
Python
Version recommandée :
Plain TextPython 3.11+Afficher plus de lignes
Vérifier :
Shellpython --versionAfficher plus de lignes

📦 Création d'un environnement virtuel (venv)
Depuis le dossier du projet :

python -m venv .venv  

Activation sous Windows
PowerShell :
 .\.venv\Scripts\Activate.ps1 
 cmd :  
 .venv\Scripts\activate

 📥 Installation des dépendances
Installer toutes les bibliothèques : pip install ultralytics opencv-python pyqt6 pyqtgraph numpy

📦 Dépendances utilisées
Ultralytics
Fournit :  YOLOv8m  ; pour la détection d'objets. 

OpenCV
Gestion :

Webcam
Traitement vidéo
Affichage des détections


PyQt6
Création de l'interface graphique.

PyQtGraph
Affichage rapide du radar 2D.

NumPy
Calculs numériques.

📂 Structure du projet

project/

│
├── lidar_ui.py
├── RPLidar_Scan.py
├── RPLFunctions.py
├── README.md
│
├── .venv/
│
🚀 Premier lancement
Exécuter :

python lidar_ui.py

 Au premier lancement : YOLO("yolov8m.pt") 

 sera téléchargé automatiquement.
Cela peut prendre quelques minutes selon la connexion Internet.
Le fichier sera ensuite conservé localement.

🎥 Utilisation
Lancer :

 python lidar_ui.py 

 La webcam s'ouvre automatiquement.

Présenter devant la caméra :

téléphone
ordinateur portable
écran
bouteille
livre
clavier
souris
chaise
sac
tasse

YOLO détectera automatiquement les objets.

Erreur ModuleNotFound
Installer les dépendances : pip install ultralytics opencv-python pyqt6 pyqtgraph numpy

📜 Licence
Projet éducatif et expérimental.
Utilisation libre pour :

démonstration
apprentissage
recherche
prototypage


👨‍💻 Auteur
Abdelkrim Garwaoui & Drissi El Bouzaidi, Aya
LIDAR VISION PRO AI
Version : 1.0
