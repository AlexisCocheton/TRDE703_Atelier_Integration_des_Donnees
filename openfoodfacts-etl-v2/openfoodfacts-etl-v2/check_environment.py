#!/usr/bin/env python3
"""Vérification rapide de l'environnement"""
import sys
import subprocess
from pathlib import Path


def check_python():
    """Vérifie Python 3.8+"""
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    print(f"✗ Python {version.major}.{version.minor} (3.8+ requis)")
    return False


def check_java():
    """Vérifie Java"""
    try:
        result = subprocess.run(['java', '-version'], capture_output=True, text=True)
        version = result.stderr.split('\n')[0]
        print(f"✓ {version}")
        return True
    except FileNotFoundError:
        print("✗ Java non trouvé (requis pour Spark)")
        print("  → sudo apt install openjdk-11-jdk")
        return False


def check_packages():
    """Vérifie les packages essentiels"""
    packages = ['pyspark', 'pandas', 'pyyaml']
    all_ok = True
    
    for pkg in packages:
        try:
            __import__(pkg)
            print(f"✓ {pkg}")
        except ImportError:
            print(f"✗ {pkg}")
            all_ok = False
    
    if not all_ok:
        print("\n  → pip install -r requirements.txt")
    
    return all_ok


def check_csv():
    """Vérifie si le CSV est présent"""
    csv_path = Path("data/raw/openfoodfacts_products.csv")
    if csv_path.exists():
        size_gb = csv_path.stat().st_size / (1024**3)
        print(f"✓ CSV présent ({size_gb:.2f} GB)")
        return True
    print("⚠️  CSV non trouvé dans data/raw/")
    print("  → Placez le fichier openfoodfacts_products.csv dans data/raw/")
    return False


def main():
    print("=" * 50)
    print("VÉRIFICATION ENVIRONNEMENT")
    print("=" * 50)
    
    checks = {
        'Python': check_python(),
        'Java': check_java(),
        'Packages': check_packages(),
        'CSV': check_csv()
    }
    
    print("\n" + "=" * 50)
    print("RÉSUMÉ")
    print("=" * 50)
    for name, ok in checks.items():
        print(f"  {'✓' if ok else '✗'} {name}")
    
    if all(checks.values()):
        print("\n✅ PRÊT À DÉMARRER!")
        print("\n→ python etl/extract/read_csv.py --limit 10000 --minimal")
        return 0
    else:
        print("\n❌ PROBLÈMES DÉTECTÉS")
        return 1


if __name__ == "__main__":
    sys.exit(main())
