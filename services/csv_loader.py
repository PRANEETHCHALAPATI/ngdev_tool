import pandas as pd
import os


def load_mapping():
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    csv_path = os.path.join(BASE_DIR,  "mapping2.csv")

    df = pd.read_csv(csv_path)

    return df


def get_row(df, build):

    return df[df["BuildNameandDevice"] == build].iloc[0] 

def get_build_name(row):

    return row["BuildName"]


def get_applicable_widgets(row):

    widgets = row["ApplicableWidgets"].split(",")

    return [w.strip() for w in widgets]

def get_applicable_devices(row):

    devices = row["Devices"].split(",")

    return [d.strip() for d in devices]

def build_catalog_url(row, catalog):

    base = row["CatalougeBaseUrl"]

    column = f"{catalog}Catalouge"  

    if row[column] == "NA" or pd.isna(row[column]):
        return "NA"
    
    else:
        catalog_urls = row[column].split(",")

        return [base + url.strip() + "/softwarecatalogue.xml" for url in catalog_urls]


def get_device(row):

    return row["Devices"]  

def get_WidgetFormat(row, widget):

    column = f"{widget}WidgetFormat"

    return row[column]


def get_builds(df):

    return df["BuildNameandDevice"].tolist()  

def get_available_catalogs(df):

    catalogs = []

    for col in df.columns:
        if col.endswith("Catalouge"):
            catalog_name = col.replace("Catalouge", "")
            catalogs.append(catalog_name) 
    
    return catalogs
