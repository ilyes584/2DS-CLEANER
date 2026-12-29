# 2DS CLEANER

Application Windows en français pour analyser une carte SD Nintendo 2DS/3DS.

## Fonctionnement
- Sélectionne la racine de la carte SD.
- Analyse le dossier `luma`.
- Le bouton **NETTOYER LUMA3DS** déplace le dossier `luma` dans un dossier de sauvegarde horodaté `2DS_CLEANER_BACKUP_...`.
- `boot.firm` et `boot.3dsx` ne sont jamais supprimés.

**Attention :** déplacer `luma` peut empêcher certaines fonctions liées au CFW de fonctionner tant que le dossier n'est pas restauré. Cette opération ne désinstalle pas le custom firmware. Garde la sauvegarde et ne la supprime pas avant d'avoir vérifié la console.

## Construire le .exe
Le workflow GitHub Actions compile automatiquement l'application sur Windows.
Dans GitHub : onglet **Actions** → workflow **Build Windows EXE** → lancer **Run workflow**.
À la fin, télécharge l'artifact `2DS-CLEANER-Windows`.

Pour compiler localement :
```powershell
py -m pip install pyinstaller
py -m PyInstaller --onefile --windowed --name "2DS-CLEANER" main.py
```
Le fichier sera dans `dist/`.
