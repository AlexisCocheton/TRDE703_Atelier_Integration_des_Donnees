# 🏗️ Architecture Technique

## Vue d'Ensemble

```
┌─────────────────────────────────────────────┐
│           ARCHITECTURE MEDALLION             │
└─────────────────────────────────────────────┘

CSV OpenFoodFacts (5GB, ~3M lignes)
         │
         ↓ PySpark Read + Schéma Explicite
    
🥉 BRONZE (Parquet, 1-2GB)
   └─ Données brutes structurées
         │
         ↓ Nettoyage + Normalisation
    
🥈 SILVER (Parquet)
   └─ Données validées et dédoublonnées
         │
         ↓ Modélisation Dimensionnelle
    
🥇 GOLD (Parquet)
   └─ Dimensions + Faits (Étoile)
         │
         ↓ JDBC Write
    
💾 MYSQL (Datamart)
   └─ Requêtes analytiques
```

---

## Composants Principaux

### 1. Extraction (Bronze)

**Fichiers**:
- `etl/extract/schema.py` - Schéma Spark (50 colonnes)
- `etl/extract/read_csv.py` - CSV → Parquet

**Colonnes Clés**:
```python
Identifiants: code, product_name, brands, categories
Nutrition (100g): energy_kcal, fat, sugars, salt, proteins
Scores: nutriscore_grade, nova_group, ecoscore_grade
Temps: last_modified_t
```

**Optimisations**:
- Schéma explicite (pas d'inférence)
- Compression Snappy
- Partitionnement automatique

---

### 2. Transformation (Silver)

**À développer**:
```python
etl/transform/
├── bronze_to_silver.py      # Nettoyage
└── quality_checks.py         # Contrôles qualité
```

**Opérations**:
- Trim, cast types, gérer nulls
- Normaliser unités (sel = 2.5 × sodium)
- Dédoublonner par code-barres
- Appliquer règles qualité (bornes nutritionnelles)

---

### 3. Modélisation (Gold)

**Modèle en Étoile**:

```
        dim_time
            │
        dim_brand ──→ fact_nutrition_snapshot ←── dim_product
            │                                          │
       dim_country                              dim_category
```

**Dimensions**:
- `dim_time`: Dates (year, month, week)
- `dim_brand`: Marques
- `dim_category`: Catégories hiérarchiques
- `dim_country`: Pays
- `dim_product`: Produits avec SCD Type 2

**Faits**:
- `fact_nutrition_snapshot`: Mesures nutritionnelles + scores

---

### 4. Chargement (MySQL)

**Stratégies**:
- Dimensions: `TRUNCATE` + `INSERT`
- Produits: SCD Type 2 (historisation)
- Faits: `INSERT ... ON DUPLICATE KEY UPDATE`

**DDL à créer**:
```sql
sql/ddl/
├── create_database.sql
├── create_dimensions.sql
└── create_facts.sql
```

---

## Configuration

### Spark (`config/config.yaml`)
```yaml
spark:
  executor_memory: "4g"
  driver_memory: "2g"
  master: "local[*]"
  
quality_rules:
  nutrient_bounds:
    sugars_100g: [0, 100]
    salt_100g: [0, 100]
  valid_nutriscore: ['a', 'b', 'c', 'd', 'e']
```

### MySQL (`config/db_config.yaml`)
```yaml
database:
  host: "localhost"
  database: "openfoodfacts_dw"
  jdbc_url: "jdbc:mysql://localhost:3306/openfoodfacts_dw"
```

---

## Métriques de Qualité

**Contrôles Automatiques**:
1. **Complétude**: % champs renseignés par produit
2. **Unicité**: Dédoublonnage par code-barres
3. **Bornes**: Valeurs nutritionnelles dans [0, 100]
4. **Cohérence**: sel ≈ 2.5 × sodium
5. **Référentiels**: Catégories, additifs valides

**Sortie**: `logs/quality_metrics_{date}.json`

---

## Performances

| Étape | Données | Temps | Optimisation |
|-------|---------|-------|--------------|
| Bronze | 5GB → 1-2GB | 20-60 min | Parquet + Compression |
| Silver | Nettoyage | 10-20 min | Broadcast joins |
| Gold | Modélisation | 5-10 min | Partitionnement |
| MySQL | Chargement | 10-30 min | Batch inserts |

**Total**: 45-120 minutes pour pipeline complet

---

## Évolutions Possibles

**Phase 1** (obligatoire):
- ✅ Extraction Bronze
- ⏳ Transformation Silver
- ⏳ Modélisation Gold
- ⏳ Chargement MySQL

**Bonus**:
- Détection anomalies (IQR)
- Multilinguisme (fr > en > fallback)
- Dashboard (Streamlit/Dash)
- Incrémental (delta loads)

---

## Stack Technique

| Composant | Technologie | Rôle |
|-----------|------------|------|
| Langage | Python 3.8+ | Développement |
| ETL | PySpark 3.5 | Traitement big data |
| Format | Parquet | Stockage colonnes |
| BDD | MySQL 8 | Datamart |
| Config | YAML | Paramètres |
| Logs | Python logging | Traçabilité |

---

## Décisions Techniques

**Pourquoi Parquet ?**
- 10-100x plus rapide que CSV
- Compression efficace (50-70%)
- Lecture sélective par colonne

**Pourquoi Schéma Explicite ?**
- Évite l'inférence coûteuse
- Types contrôlés
- Documentation du modèle

**Pourquoi Medallion ?**
- Séparation des responsabilités
- Reproductibilité
- Qualité progressive

---

## Diagrammes

### Pipeline ETL
```
┌─────┐    ┌────────┐    ┌────────┐    ┌───────┐
│ CSV │ -> │ Bronze │ -> │ Silver │ -> │ Gold  │ -> │ MySQL │
└─────┘    └────────┘    └────────┘    └───────┘    └───────┘
  5GB        1-2GB         ~1GB          ~800MB       Tables
```

### Flux de Données
```
Extract     Transform              Load
   │            │                   │
   │    ┌───────┴────────┐          │
   │    │                │          │
Bronze  Silver          Gold     MySQL
```

---

**Version**: 1.0.0  
**Date**: Novembre 2025
