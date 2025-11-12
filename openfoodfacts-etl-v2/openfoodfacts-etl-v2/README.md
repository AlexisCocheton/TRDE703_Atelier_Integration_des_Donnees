# 🍎 ETL OpenFoodFacts - Nutrition & Qualité

**Module**: TRDE703 Atelier Intégration des Données | **Année**: 2025-2026

---

## 🎯 Objectif

Créer un pipeline ETL avec Apache Spark (PySpark) pour transformer les données OpenFoodFacts en datamart analytique MySQL.

**Stack**: Python + PySpark + MySQL

---

## 📁 Structure

```
openfoodfacts-etl/
├── config/
│   ├── config.yaml              # Configuration principale
│   ├── db_config.yaml           # Credentials MySQL
│   └── spark_config.py          # Session Spark
├── data/
│   ├── raw/                     # CSV source (~5GB)
│   ├── bronze/                  # Parquet brut
│   ├── silver/                  # Données nettoyées
│   └── gold/                    # Modèle en étoile
├── etl/
│   ├── extract/
│   │   ├── schema.py           # Schéma Spark
│   │   └── read_csv.py         # CSV → Bronze
│   ├── transform/              # Bronze → Silver → Gold
│   └── load/                   # Gold → MySQL
├── sql/
│   ├── ddl/                    # CREATE TABLE
│   └── queries/                # Requêtes analytiques
└── logs/                       # Logs d'exécution
```

---

## 🚀 Installation

```bash
# 1. Environnement
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 2. Vérifier
python check_environment.py

# 3. Configurer MySQL (créer depuis .example)
cp config/db_config.yaml.example config/db_config.yaml
# Éditer avec vos credentials
```

---

## 📊 Utilisation

### Extraction (CSV → Bronze)
```bash
# Placer votre CSV dans data/raw/openfoodfacts_products.csv

# Test rapide (10k lignes)
python etl/extract/read_csv.py --limit 10000 --minimal

# Traitement complet
python etl/extract/read_csv.py
```

**Résultat**: `data/bronze/openfoodfacts_raw.parquet`

---

## 🏗️ Architecture ETL

```
CSV (5GB)
    ↓
[Bronze] Parquet brut (~1-2GB)
    ↓
[Silver] Nettoyage + Qualité
    ↓
[Gold] Modèle en étoile (Dimensions + Faits)
    ↓
[MySQL] Datamart analytique
```

---

## 📋 Livrables Attendus

✅ **Code**
- Pipeline Spark reproductible
- Scripts SQL (DDL/DML)
- Métriques de qualité

✅ **Documentation**
- Architecture technique
- Dictionnaire de données
- Requêtes analytiques

✅ **Qualité**
- Règles de validation
- Rapport before/after
- Gestion anomalies

---

## 📈 Critères d'Évaluation (100 pts)

| Critère | Points |
|---------|--------|
| Collecte & incrémental | 20 |
| Qualité & métriques | 20 |
| Modèle Datamart | 20 |
| ETL Spark | 25 |
| Requêtes SQL | 10 |
| Documentation | 5 |

---

## 🔄 Étapes Suivantes

**Étape 1**: ✅ Extraction (Bronze)  
**Étape 2**: Transformation (Silver)  
**Étape 3**: Modélisation (Gold)  
**Étape 4**: Chargement MySQL + Analyses

---

## ⚙️ Configuration

### Spark
```yaml
spark:
  executor_memory: "4g"
  driver_memory: "2g"
  master: "local[*]"
```

### MySQL
```yaml
database:
  host: "localhost"
  database: "openfoodfacts_dw"
  user: "your_user"
  password: "your_password"
```

---

## 🆘 Problèmes Courants

**Java non trouvé**
```bash
sudo apt install openjdk-11-jdk  # Linux
brew install openjdk@11          # Mac
```

**Mémoire insuffisante**
```bash
python etl/extract/read_csv.py --limit 100000
```

**Logs**: Consultez `logs/extract_*.log`

---

## 📚 Documentation

- `docs/QUICK_START.md` - Guide de démarrage
- `docs/ARCHITECTURE.md` - Architecture détaillée
- Code Python entièrement commenté

---

**Prérequis**: Python 3.8+ | Java 8/11 | 8GB RAM | 20GB disque
