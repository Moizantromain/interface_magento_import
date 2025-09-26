import pandas as pd
from magento_importer.product_importer_validator import ProductImporterValidator


def make_df(data):
    """Helper pour construire un DataFrame test rapidement"""
    return pd.DataFrame(data)


def test_missing_columns(tmp_path):
    df = make_df({
        "sku": ["A1"],
        "name": ["Produit A"],
        "qty": [10],
    })
    file = tmp_path / "test.xlsx"
    df.to_excel(file, index=False)

    validator = ProductImporterValidator(file).run_validations()
    assert "Colonnes manquantes: ['price']" in validator.get_errors()


def test_invalid_price_type(tmp_path):
    df = make_df({
        "sku": ["A1"],
        "name": ["Produit A"],
        "price": ["abc"],  # mauvais type
        "qty": [10],
    })
    file = tmp_path / "test.xlsx"
    df.to_excel(file, index=False)

    validator = ProductImporterValidator(file).run_validations()
    assert "La colonne 'price' doit être numérique" in validator.get_errors()


def test_duplicate_sku(tmp_path):
    df = make_df({
        "sku": ["A1", "A1"],  # doublon
        "name": ["Produit A", "Produit B"],
        "price": [10, 20],
        "qty": [5, 10],
    })
    file = tmp_path / "test.xlsx"
    df.to_excel(file, index=False)

    validator = ProductImporterValidator(file).run_validations()
    assert "Des SKU en doublon existent dans le fichier" in validator.get_errors()


def test_valid_file(tmp_path):
    df = make_df({
        "sku": ["A1", "B2"],
        "name": ["Produit A", "Produit B"],
        "price": [10.5, 20.0],
        "qty": [5, 10],
    })
    file = tmp_path / "test.xlsx"
    df.to_excel(file, index=False)

    validator = ProductImporterValidator(file).run_validations()
    assert validator.is_valid()
    assert validator.get_errors() == []
