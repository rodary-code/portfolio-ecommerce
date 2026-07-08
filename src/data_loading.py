"""Funções utilitárias para carregar as tabelas brutas do dataset Olist."""
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

TABLE_FILES = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
    "geolocation": "olist_geolocation_dataset.csv",
}

DATE_COLUMNS = {
    "orders": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ],
    "order_reviews": ["review_creation_date", "review_answer_timestamp"],
    "order_items": ["shipping_limit_date"],
}


def load_table(name: str) -> pd.DataFrame:
    """Carrega uma tabela bruta do Olist pelo nome lógico (ver TABLE_FILES)."""
    path = RAW_DIR / TABLE_FILES[name]
    parse_dates = DATE_COLUMNS.get(name)
    return pd.read_csv(path, parse_dates=parse_dates)


def load_all_tables() -> dict[str, pd.DataFrame]:
    """Carrega todas as tabelas do dataset em um dicionário {nome: DataFrame}."""
    return {name: load_table(name) for name in TABLE_FILES}
