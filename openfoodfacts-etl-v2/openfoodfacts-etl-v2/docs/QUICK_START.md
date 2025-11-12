# 🚀 Guide de Démarrage Rapide

## Prérequis
- Python 3.8+
- Java 8 ou 11 (pour Spark)
- 8GB RAM minimum
- CSV OpenFoodFacts déjà téléchargé

---

## Installation (5 minutes)

```bash
# 1. Créer l'environnement
cd openfoodfacts-etl
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Vérifier l'installation
python check_environment.py
```

---

## Lancement (Étape 1 - Extraction)

### 1️⃣ Préparer les données
Placer votre CSV dans `data/raw/openfoodfacts_products.csv`

### 2️⃣ Test rapide (recommandé)
```bash
python etl/extract/read_csv.py --limit 10000 --minimal
```
⏱️ Durée: 1-2 minutes

### 3️⃣ Traitement complet
```bash
python etl/extract/read_csv.py
```
⏱️ Durée: 20-60 minutes selon votre machine

### 4️⃣ Vérifier les résultats
```bash
ls -lh data/bronze/              # Doit contenir openfoodfacts_raw.parquet/
tail -f logs/extract_*.log       # Consulter les logs
```

---

## Résultat Attendu

✅ Fichier Parquet Bronze créé  
✅ ~1-2GB (vs 5GB CSV original)  
✅ Statistiques affichées:
- Nombre de lignes
- Produits uniques  
- Taux de complétude

---

## Tester le Schéma

```bash
python etl/extract/schema.py
```
Affiche les 50 colonnes définies et leurs types.

---

## Options Utiles

```bash
# Limiter le nombre de lignes
--limit 10000

# Utiliser le schéma minimal (plus rapide)
--minimal

# Combiné
python etl/extract/read_csv.py --limit 1000 --minimal
```

---

## Dépannage Express

| Problème | Solution |
|----------|----------|
| Java not found | `sudo apt install openjdk-11-jdk` |
| Out of memory | Utiliser `--limit 50000` |
| CSV non trouvé | Vérifier `data/raw/openfoodfacts_products.csv` |

---

## Configuration MySQL (pour étapes 2-4)

```bash
# Créer la config
cp config/db_config.yaml.example config/db_config.yaml

# Dans MySQL
CREATE DATABASE openfoodfacts_dw;
```

---

## Prochaine Étape

Une fois l'extraction terminée, passer à:
- **Étape 2**: Transformation et qualité
- Développer `etl/transform/bronze_to_silver.py`

---

## Commandes Essentielles

```bash
# Environnement
python check_environment.py

# Extraction
python etl/extract/read_csv.py --limit 10000

# Logs
tail -f logs/extract_*.log
```

**Temps total étape 1**: 30-90 minutes (téléchargement + traitement)
