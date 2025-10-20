import pandas as pd
from pathlib import Path

def procesar_csv(ruta_csv):
    """
    Lee un CSV y genera dos archivos Excel: instalados y fallidos.
    Devuleve los DataFrames generados.
    """
    try:
        df = pd.read_csv(ruta_csv)
    except Exception as e:
        raise Exception(f"Unable to read the CSV: {e}")
    
    columnas_deseadas = [
        "Name", "Device Type", "Company Name", "OS", "Classifications",
        "KB Article", "Latest Patch Title", "Last Assessed",
        "Latest Patch Release Date", "Patch Status", "NOC Recommends"
    ]
    columnas_existentes = [c for c in columnas_deseadas if c in df.columns]
    df = df[columnas_existentes]

    if "Patch Status" not in df.columns:
        raise Exception("No se encontro la columna 'Patch Status'.")
    
    df["Patch Status"] = df["Patch Status"].astype(str).str.strip().str.lower()

    df_fallos = df[df["Patch Status"].str.contains("failed", case=False, na=False)]
    df_instalados = df[df["Patch Status"].str.contains("installed", case=False, na=False)]

    base = Path(ruta_csv).stem
    ruta_fallos = Path(ruta_csv).with_name(base + "_missing_updates.xlsx")
    ruta_instalados = Path(ruta_csv).with_name(base + "_installed.xlxs")

    try:
        df_fallos.to_excel(ruta_fallos, index=False)
        df_instalados.to_excel(ruta_instalados, index=False)
    except Exception as e:
        raise Exception(f"Unable to save the files: {e}")
    
    return df_fallos, df_instalados