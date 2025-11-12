"""
Lecture du CSV OpenFoodFacts avec PySpark
Étape 1: Extraction - CSV → Bronze

Prérequis: Le CSV doit être dans data/raw/openfoodfacts_products.csv
"""
import sys
import logging
from pathlib import Path
from datetime import datetime
import yaml

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, countDistinct

sys.path.append(str(Path(__file__).parent.parent.parent))
from config.spark_config import create_spark_session, stop_spark_session
from etl.extract.schema import get_openfoodfacts_schema, get_minimal_schema


def setup_logging():
    """Configure le logging"""
    log_dir = Path(__file__).parent.parent.parent / "logs"
    log_dir.mkdir(exist_ok=True)
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(
                log_dir / f"extract_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
            ),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


def load_config():
    """Charge la configuration"""
    config_path = Path(__file__).parent.parent.parent / "config" / "config.yaml"
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def read_csv_to_dataframe(spark, csv_path, limit=None, use_minimal_schema=False):
    """
    Lit le CSV OpenFoodFacts et le charge en DataFrame Spark
    
    Args:
        spark: Session Spark
        csv_path: Chemin du fichier CSV
        limit: Nombre de lignes max (None = toutes)
        use_minimal_schema: Schéma minimal pour tests rapides
        
    Returns:
        DataFrame Spark
    """
    logger = logging.getLogger(__name__)
    logger.info(f"Lecture CSV: {csv_path}")
    
    # Choisir le schéma
    schema = get_minimal_schema() if use_minimal_schema else get_openfoodfacts_schema()
    logger.info(f"Schéma: {'minimal' if use_minimal_schema else 'complet'} ({len(schema.fields)} colonnes)")
    
    # Lire le CSV
    df = spark.read \
        .schema(schema) \
        .option('header', True) \
        .option('sep', '\t') \
        .option('quote', '"') \
        .option('multiLine', True) \
        .option('mode', 'PERMISSIVE') \
        .csv(str(csv_path))
    
    # Limiter si demandé
    if limit:
        logger.info(f"Limitation: {limit} lignes")
        df = df.limit(limit)
    
    logger.info("✓ Données chargées")
    return df


def show_stats(df):
    """Affiche des statistiques sur le DataFrame"""
    logger = logging.getLogger(__name__)
    
    logger.info("=" * 60)
    logger.info("STATISTIQUES")
    logger.info("=" * 60)
    
    # Nombre de lignes
    row_count = df.count()
    logger.info(f"Lignes: {row_count:,}")
    
    # Statistiques sur colonnes clés
    key_cols = ['code', 'product_name', 'brands', 'nutriscore_grade']
    stats = df.select([
        count(col(c)).alias(f"{c}_count") for c in key_cols if c in df.columns
    ] + [
        countDistinct(col(c)).alias(f"{c}_distinct") for c in key_cols if c in df.columns
    ]).collect()[0]
    
    for col_name in key_cols:
        if col_name in df.columns:
            cnt = stats[f"{col_name}_count"]
            distinct = stats[f"{col_name}_distinct"]
            null_pct = 100 * (1 - cnt / row_count)
            
            logger.info(f"\n{col_name}:")
            logger.info(f"  Remplis: {cnt:,} ({100-null_pct:.1f}%)")
            logger.info(f"  Distincts: {distinct:,}")
    
    # Échantillon
    logger.info("\n" + "=" * 60)
    logger.info("ÉCHANTILLON (5 premières lignes)")
    logger.info("=" * 60)
    df.show(5, truncate=50)


def save_to_bronze(df, output_path):
    """Sauvegarde en Parquet Bronze"""
    logger = logging.getLogger(__name__)
    logger.info(f"Sauvegarde Bronze: {output_path}")
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    df.write \
        .mode('overwrite') \
        .parquet(str(output_path))
    
    # Taille
    total_size = sum(f.stat().st_size for f in output_path.rglob('*.parquet') if f.is_file())
    logger.info(f"✓ Bronze créé: {total_size / (1024**3):.2f} GB")


def main(limit=None, minimal=False):
    """Fonction principale d'extraction"""
    logger = setup_logging()
    
    logger.info("=" * 60)
    logger.info("EXTRACTION - CSV → BRONZE")
    logger.info("=" * 60)
    
    # Configuration
    config = load_config()
    base_dir = Path(__file__).parent.parent.parent
    
    csv_path = base_dir / config['paths']['raw_data'] / config['data_sources']['csv_filename']
    bronze_path = base_dir / config['paths']['bronze_data'] / "openfoodfacts_raw.parquet"
    
    # Vérifier CSV existe
    if not csv_path.exists():
        logger.error(f"✗ CSV introuvable: {csv_path}")
        logger.error("Placez le fichier dans data/raw/openfoodfacts_products.csv")
        return False
    
    logger.info(f"CSV trouvé: {csv_path.name} ({csv_path.stat().st_size / (1024**3):.2f} GB)")
    
    # Spark
    logger.info("Initialisation Spark...")
    spark = create_spark_session("OpenFoodFacts_Extract")
    
    try:
        # Lecture
        df = read_csv_to_dataframe(spark, csv_path, limit=limit, use_minimal_schema=minimal)
        
        # Stats
        show_stats(df)
        
        # Sauvegarde
        save_to_bronze(df, bronze_path)
        
        logger.info("\n" + "=" * 60)
        logger.info("✓ EXTRACTION TERMINÉE")
        logger.info("=" * 60)
        logger.info(f"Données Bronze: {bronze_path}")
        
        return True
        
    except Exception as e:
        logger.error(f"✗ Erreur: {e}")
        import traceback
        traceback.print_exc()
        return False
        
    finally:
        stop_spark_session(spark)


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Lit le CSV OpenFoodFacts et crée Bronze")
    parser.add_argument('--limit', type=int, help="Limite de lignes (tests)")
    parser.add_argument('--minimal', action='store_true', help="Schéma minimal")
    
    args = parser.parse_args()
    sys.exit(0 if main(limit=args.limit, minimal=args.minimal) else 1)
