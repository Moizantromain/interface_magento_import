"""
This module provides a validator for product import files.
"""
# To run this script, you need to install the pandas library.
# You can install it using pip: pip install pandas

import pandas as pd

class ProductImporterValidator:
    REQUIRED_COLUMNS = ["sku", "name", "price", "qty"]

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.df = None
        self.errors = []

    def load(self):
        try:
            self.df = pd.read_excel(self.filepath)
        except Exception as e:
            self.errors.append(f"Erreur de lecture du fichier: {e}")
        return self

    def validate_columns(self):
        if self.df is not None:
            missing = [col for col in self.REQUIRED_COLUMNS if col not in self.df.columns]
            if missing:
                self.errors.append(f"Colonnes manquantes: {missing}")
        return self

    def validate_types(self):
        if self.df is not None:
            if "price" in self.df.columns and not pd.api.types.is_numeric_dtype(self.df["price"]):
                self.errors.append("La colonne 'price' doit être numérique")
            if "qty" in self.df.columns and not pd.api.types.is_integer_dtype(self.df["qty"]):
                self.errors.append("La colonne 'qty' doit être un entier")
        return self

    def validate_unique_sku(self):
        if self.df is not None and "sku" in self.df.columns:
            if self.df["sku"].duplicated().any():
                self.errors.append("Des SKU en doublon existent dans le fichier")
        return self

    def run_validations(self):
        return (self
                .load()
                .validate_columns()
                .validate_types()
                .validate_unique_sku())

    def is_valid(self):
        return len(self.errors) == 0

    def get_errors(self):
        return self.errors
