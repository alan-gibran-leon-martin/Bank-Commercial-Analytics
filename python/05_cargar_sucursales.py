import pandas as pd
import pyodbc
from pathlib import Path

directorio_base = Path(__file__).parent
carpeta = directorio_base.parent/ 'data_raw'

DiccionarioSucursales= pd.read_csv(carpeta/"DiccionarioSucursales.csv")

try:
    conexion= pyodbc.connect('DRIVER={SQL Server}; SERVER=DESKTOP-41LT9TC;DATABASE=BankCommercialAnalytics;Trusted_Connection=yes')
    print("conexion exitosa")
    cursor= conexion.cursor()
    for indice, fila in DiccionarioSucursales.iterrows():
        NombreSucursal = fila["NombreSucursal"]
        Estado= fila["Estado"]
        Region= fila["Region"]
        TipoSucursal= fila["TipoSucursal"]
        GerenciaRegional= fila["GerenciaRegional"]
        Activa= fila["Activa"]
        cursor.execute("""INSERT INTO DimSucursales (NombreSucursal, Estado, Region, TipoSucursal, GerenciaRegional, Activa) VALUES(?,?,?,?,?,?)""", NombreSucursal, Estado, Region, TipoSucursal, GerenciaRegional, Activa)
    conexion.commit()

except Exception as ex:
    print(ex)

finally:
    conexion.close()
    print("conexion cerrada")
