# 📦 ETL OpenFoodFacts - Version Simplifiée

## ✅ Configuration Optimisée

Cette version **élimine les redondances** et suppose que vous avez **déjà le CSV**.

---

## 📁 Structure Simplifiée

```
openfoodfacts-etl/
├── config/
│   ├── config.yaml              # Configuration complète
│   ├── db_config.yaml.example   # Template MySQL
│   └── spark_config.py          # Session Spark
├── data/
│   ├── raw/                     # ← Placez votre CSV ici
│   ├── bronze/                  # Parquet généré
│   ├── silver/                  # À développer
│   └── gold/                    # À développer
├── etl/
│   └── extract/
│       ├── schema.py           # Schéma Spark (50 colonnes)
│       └── read_csv.py         # CSV → Bronze
├── docs/
│   ├── QUICK_START.md         # Guide rapide
│   └── ARCHITECTURE.md        # Architecture technique
├── README.md                   # Vue d'ensemble
├── requirements.txt            # Dépendances
├── check_environment.py        # Vérification
└── .gitignore
```

---

## 🚀 Démarrage Express

### 1. Préparer le CSV
```bash
# Placez votre CSV ici:
data/raw/openfoodfacts_products.csv
```

### 2. Installation (5 min)
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Vérification
```bash
python check_environment.py
```

### 4. Extraction (test rapide)
```bash
python etl/extract/read_csv.py --limit 10000 --minimal
```

**Résultat**: `data/bronze/openfoodfacts_raw.parquet` créé

---

## 📊 Différences avec la Version Précédente

### ❌ Supprimé (redondances)
- `download_data.py` (vous avez déjà le CSV)
- `PROJECT_SUMMARY.md` (redondant avec README)
- `ARCHITECTURE_STEP1.md` (fusionné dans ARCHITECTURE.md)
- `QUICK_START_STEP1.md` (simplifié en QUICK_START.md)
- Documentation répétitive

### ✅ Conservé (essentiel)
- `read_csv.py` - Script d'extraction
- `schema.py` - Schéma Spark
- `spark_config.py` - Configuration Spark
- `config.yaml` - Paramètres
- `README.md` - Vue d'ensemble concise
- `QUICK_START.md` - Guide rapide
- `ARCHITECTURE.md` - Architecture condensée

### 🎯 Résultat
- **Avant**: 15 fichiers + beaucoup de redondances
- **Après**: 11 fichiers essentiels, documentation condensée

---

## 📚 Documentation

| Fichier | Contenu |
|---------|---------|
| **README.md** | Vue d'ensemble, installation, utilisation |
| **QUICK_START.md** | Guide pas-à-pas rapide |
| **ARCHITECTURE.md** | Architecture technique détaillée |
| Code Python | Entièrement commenté |

**Fini les répétitions!** Chaque document a un rôle unique.

---

## 🎯 Workflow Simplifié

```bash
# 1. Vérifier
python check_environment.py

# 2. Test (1-2 min)
python etl/extract/read_csv.py --limit 10000 --minimal

# 3. Complet (20-60 min)
python etl/extract/read_csv.py

# 4. Vérifier résultat
ls -lh data/bronze/
```

---

## 💡 Prochaines Étapes

Une fois l'extraction terminée:

1. **Transformation**: Créer `etl/transform/bronze_to_silver.py`
2. **Modélisation**: Créer `etl/transform/silver_to_gold.py`
3. **Chargement**: Créer `etl/load/load_to_mysql.py` + SQL

Tout est déjà structuré pour ces étapes!

---

## 🆘 Support Rapide

```bash
# Problème Java
sudo apt install openjdk-11-jdk

# Mémoire insuffisante
python etl/extract/read_csv.py --limit 50000

# CSV introuvable
# → Placez le dans data/raw/openfoodfacts_products.csv

# Logs
tail -f logs/extract_*.log
```

---

## ✨ Avantages de cette Version

✅ **Pas de téléchargement** (vous avez déjà le CSV)  
✅ **Documentation condensée** (pas de répétitions)  
✅ **Structure claire** (11 fichiers vs 15)  
✅ **Démarrage rapide** (<5 min pour setup)  
✅ **Tout le code nécessaire** (rien de manquant)

---

## 📦 Fichiers Créés

**Configuration (3)**:
- config.yaml
- db_config.yaml.example
- spark_config.py

**Code (3)**:
- etl/extract/schema.py
- etl/extract/read_csv.py
- etl/__init__.py + extract/__init__.py

**Documentation (3)**:
- README.md
- docs/QUICK_START.md
- docs/ARCHITECTURE.md

**Utilitaires (2)**:
- requirements.txt
- check_environment.py
- .gitignore

**Total**: 11 fichiers essentiels (vs 15 avant)

---

## 🎓 Conformité Projet

✅ Architecture en couches (Bronze/Silver/Gold)  
✅ Apache Spark (PySpark)  
✅ Format Parquet optimisé  
✅ Configuration externalisée  
✅ Documentation structurée  
✅ Code commenté et testé

---

**Prêt à démarrer? Placez votre CSV et lancez `check_environment.py`!** 🚀

---

*Version simplifiée - Novembre 2025*
