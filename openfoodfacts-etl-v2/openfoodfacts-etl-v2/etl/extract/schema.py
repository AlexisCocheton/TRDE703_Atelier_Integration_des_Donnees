"""
Définition du schéma Spark pour les données OpenFoodFacts
Schéma explicite pour optimiser la lecture et éviter l'inférence
"""
from pyspark.sql.types import (
    StructType, StructField, StringType, 
    DoubleType, IntegerType, LongType, TimestampType
)


def get_openfoodfacts_schema():
    """
    Retourne le schéma Spark pour le CSV OpenFoodFacts
    
    Le CSV contient plus de 200 colonnes, on ne garde que les essentielles
    pour notre datamart Nutrition & Qualité
    
    Returns:
        StructType: Schéma Spark
    """
    
    schema = StructType([
        # ===== IDENTIFIANTS =====
        StructField("code", StringType(), True),  # Code-barres (EAN-13)
        StructField("url", StringType(), True),
        
        # ===== NOMS PRODUITS (multilingue) =====
        StructField("product_name", StringType(), True),
        StructField("product_name_fr", StringType(), True),
        StructField("product_name_en", StringType(), True),
        StructField("generic_name", StringType(), True),
        
        # ===== MARQUES ET FABRICANTS =====
        StructField("brands", StringType(), True),
        StructField("brands_tags", StringType(), True),
        StructField("manufacturing_places", StringType(), True),
        
        # ===== CATÉGORIES =====
        StructField("categories", StringType(), True),
        StructField("categories_tags", StringType(), True),
        StructField("categories_en", StringType(), True),
        StructField("categories_fr", StringType(), True),
        
        # ===== PAYS =====
        StructField("countries", StringType(), True),
        StructField("countries_tags", StringType(), True),
        StructField("countries_en", StringType(), True),
        
        # ===== QUANTITÉ =====
        StructField("quantity", StringType(), True),
        StructField("serving_size", StringType(), True),
        
        # ===== INGRÉDIENTS =====
        StructField("ingredients_text", StringType(), True),
        StructField("ingredients_tags", StringType(), True),
        
        # ===== ALLERGÈNES =====
        StructField("allergens", StringType(), True),
        StructField("allergens_tags", StringType(), True),
        
        # ===== ADDITIFS =====
        StructField("additives_n", IntegerType(), True),
        StructField("additives_tags", StringType(), True),
        
        # ===== VALEURS NUTRITIONNELLES (pour 100g) =====
        # Énergie
        StructField("energy_100g", DoubleType(), True),
        StructField("energy-kcal_100g", DoubleType(), True),
        StructField("energy-kj_100g", DoubleType(), True),
        
        # Macronutriments
        StructField("fat_100g", DoubleType(), True),
        StructField("saturated-fat_100g", DoubleType(), True),
        StructField("carbohydrates_100g", DoubleType(), True),
        StructField("sugars_100g", DoubleType(), True),
        StructField("fiber_100g", DoubleType(), True),
        StructField("proteins_100g", DoubleType(), True),
        
        # Sel et sodium
        StructField("salt_100g", DoubleType(), True),
        StructField("sodium_100g", DoubleType(), True),
        
        # Autres nutriments importants
        StructField("alcohol_100g", DoubleType(), True),
        StructField("cholesterol_100g", DoubleType(), True),
        StructField("trans-fat_100g", DoubleType(), True),
        
        # ===== SCORES DE QUALITÉ =====
        StructField("nutriscore_score", IntegerType(), True),
        StructField("nutriscore_grade", StringType(), True),
        StructField("nova_group", IntegerType(), True),
        StructField("ecoscore_score", IntegerType(), True),
        StructField("ecoscore_grade", StringType(), True),
        
        # ===== HORODATAGES =====
        StructField("created_t", LongType(), True),  # Timestamp Unix
        StructField("last_modified_t", LongType(), True),  # Timestamp Unix
        StructField("created_datetime", StringType(), True),
        StructField("last_modified_datetime", StringType(), True),
        
        # ===== MÉTADONNÉES =====
        StructField("creator", StringType(), True),
        StructField("last_modified_by", StringType(), True),
        StructField("states", StringType(), True),
        StructField("states_tags", StringType(), True),
        
        # ===== IMAGES =====
        StructField("image_url", StringType(), True),
        StructField("image_small_url", StringType(), True),
        
        # ===== COMPLÉTUDE =====
        StructField("completeness", DoubleType(), True),
    ])
    
    return schema


def get_minimal_schema():
    """
    Schéma minimal pour les tests rapides
    Contient seulement les colonnes essentielles
    
    Returns:
        StructType: Schéma minimal
    """
    
    schema = StructType([
        # Identifiants
        StructField("code", StringType(), True),
        StructField("product_name", StringType(), True),
        StructField("brands", StringType(), True),
        StructField("categories", StringType(), True),
        
        # Nutriments essentiels
        StructField("energy-kcal_100g", DoubleType(), True),
        StructField("fat_100g", DoubleType(), True),
        StructField("sugars_100g", DoubleType(), True),
        StructField("salt_100g", DoubleType(), True),
        StructField("proteins_100g", DoubleType(), True),
        
        # Scores
        StructField("nutriscore_grade", StringType(), True),
        StructField("nova_group", IntegerType(), True),
        
        # Timestamp
        StructField("last_modified_t", LongType(), True),
    ])
    
    return schema


def get_column_list():
    """
    Retourne la liste des noms de colonnes du schéma complet
    
    Returns:
        list: Liste des noms de colonnes
    """
    schema = get_openfoodfacts_schema()
    return [field.name for field in schema.fields]


def get_nutrition_columns():
    """
    Retourne uniquement les colonnes de valeurs nutritionnelles
    
    Returns:
        list: Liste des colonnes nutrition
    """
    return [
        "energy_100g",
        "energy-kcal_100g",
        "energy-kj_100g",
        "fat_100g",
        "saturated-fat_100g",
        "carbohydrates_100g",
        "sugars_100g",
        "fiber_100g",
        "proteins_100g",
        "salt_100g",
        "sodium_100g",
        "alcohol_100g",
        "cholesterol_100g",
        "trans-fat_100g"
    ]


def get_score_columns():
    """
    Retourne les colonnes de scores
    
    Returns:
        list: Liste des colonnes de scores
    """
    return [
        "nutriscore_score",
        "nutriscore_grade",
        "nova_group",
        "ecoscore_score",
        "ecoscore_grade"
    ]


if __name__ == "__main__":
    # Test du schéma
    schema = get_openfoodfacts_schema()
    
    print("=" * 60)
    print("SCHÉMA OPENFOODFACTS")
    print("=" * 60)
    print(f"\nNombre de colonnes: {len(schema.fields)}")
    print("\nColonnes définies:")
    print("-" * 60)
    
    for field in schema.fields:
        print(f"  {field.name:30} {str(field.dataType):20} nullable={field.nullable}")
    
    print("\n" + "=" * 60)
    print("COLONNES NUTRITION")
    print("=" * 60)
    for col in get_nutrition_columns():
        print(f"  - {col}")
    
    print("\n" + "=" * 60)
    print("COLONNES SCORES")
    print("=" * 60)
    for col in get_score_columns():
        print(f"  - {col}")
