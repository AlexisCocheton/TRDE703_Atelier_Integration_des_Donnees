"""
Configuration Spark pour le projet OpenFoodFacts ETL
"""
from pyspark.sql import SparkSession
from pyspark.conf import SparkConf
import yaml
import os


def load_config():
    """Charge la configuration depuis config.yaml"""
    config_path = os.path.join(
        os.path.dirname(__file__), 
        'config.yaml'
    )
    
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def create_spark_session(app_name=None):
    """
    Crée et configure une session Spark optimisée pour l'ETL
    
    Args:
        app_name: Nom de l'application (optionnel)
        
    Returns:
        SparkSession configurée
    """
    config = load_config()
    spark_config = config['spark']
    
    # Nom de l'application
    if app_name is None:
        app_name = spark_config['app_name']
    
    # Configuration Spark
    conf = SparkConf()
    conf.setAppName(app_name)
    conf.setMaster(spark_config['master'])
    
    # Mémoire
    conf.set("spark.executor.memory", spark_config['executor_memory'])
    conf.set("spark.driver.memory", spark_config['driver_memory'])
    conf.set("spark.driver.maxResultSize", spark_config['max_result_size'])
    
    # Optimisations pour CSV
    conf.set("spark.sql.files.maxPartitionBytes", "134217728")  # 128MB
    conf.set("spark.sql.adaptive.enabled", "true")
    conf.set("spark.sql.adaptive.coalescePartitions.enabled", "true")
    
    # Broadcast join threshold
    if config['execution']['enable_broadcast_join']:
        broadcast_size = config['execution']['broadcast_threshold']
        # Convertir en bytes (ex: "10MB" -> 10485760)
        if broadcast_size.endswith('MB'):
            size_bytes = int(broadcast_size[:-2]) * 1024 * 1024
        elif broadcast_size.endswith('GB'):
            size_bytes = int(broadcast_size[:-2]) * 1024 * 1024 * 1024
        else:
            size_bytes = 10485760  # 10MB par défaut
        
        conf.set("spark.sql.autoBroadcastJoinThreshold", str(size_bytes))
    
    # Compression Parquet
    conf.set("spark.sql.parquet.compression.codec", 
             spark_config['parquet_compression'])
    
    # Configuration JDBC pour MySQL
    conf.set("spark.jars.packages", 
             "mysql:mysql-connector-java:8.0.33")
    
    # Créer la session
    spark = SparkSession.builder \
        .config(conf=conf) \
        .getOrCreate()
    
    # Niveau de log
    log_level = config.get('logging', {}).get('level', 'WARN')
    spark.sparkContext.setLogLevel(log_level)
    
    return spark


def get_jdbc_properties():
    """
    Retourne les propriétés JDBC pour la connexion MySQL
    
    Returns:
        dict: Propriétés de connexion
    """
    db_config_path = os.path.join(
        os.path.dirname(__file__), 
        'db_config.yaml'
    )
    
    with open(db_config_path, 'r', encoding='utf-8') as f:
        db_config = yaml.safe_load(f)
    
    db = db_config['database']
    
    jdbc_url = f"jdbc:mysql://{db['host']}:{db['port']}/{db['database']}"
    
    properties = {
        "user": db['user'],
        "password": db['password'],
        "driver": db['driver'],
        "useSSL": str(db['options']['useSSL']).lower(),
        "allowPublicKeyRetrieval": str(db['options']['allowPublicKeyRetrieval']).lower(),
        "serverTimezone": db['options']['serverTimezone'],
        "rewriteBatchedStatements": str(db['options']['rewriteBatchedStatements']).lower()
    }
    
    return jdbc_url, properties


def stop_spark_session(spark):
    """
    Arrête proprement la session Spark
    
    Args:
        spark: Session Spark à arrêter
    """
    if spark is not None:
        spark.stop()


# Configuration par défaut
DEFAULT_CSV_OPTIONS = {
    'header': True,
    'inferSchema': False,
    'sep': '\t',
    'quote': '"',
    'escape': '\\',
    'multiLine': True,
    'encoding': 'UTF-8',
    'mode': 'PERMISSIVE',  # Continue même si lignes malformées
    'columnNameOfCorruptRecord': '_corrupt_record'
}


if __name__ == "__main__":
    # Test de la configuration
    print("Test de la configuration Spark...")
    
    spark = create_spark_session("TestConfig")
    print(f"✓ Session Spark créée: {spark.sparkContext.appName}")
    print(f"✓ Version Spark: {spark.version}")
    print(f"✓ Master: {spark.sparkContext.master}")
    
    jdbc_url, props = get_jdbc_properties()
    print(f"✓ JDBC URL: {jdbc_url}")
    print(f"✓ User: {props['user']}")
    
    stop_spark_session(spark)
    print("✓ Session Spark arrêtée")
