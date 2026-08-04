import pyodbc
import pandas as pd
from pathlib import Path

directorio_base = Path(__file__).parent
carpeta = directorio_base.parent/ 'data_raw'

df=pd.read_csv(carpeta/"DiccionarioProductos.csv")


try:
    conexion = pyodbc.connect('DRIVER={SQL Server};SERVER=DESKTOP-41LT9TC;DATABASE=BankCommercialAnalytics;Trusted_Connection=yes')
    print("conexion exitosa")
    cursor = conexion.cursor()
    for indice, fila in df.iterrows():
        Nombre= fila["Nombre"]         
        Categoria= fila["Categoria"]
        Precio= fila["Precio"]            
        Comision= fila["Comision"]          
        SaldoMinimo= fila["SaldoMinimo"]      
        RequiereNomina= fila["RequiereNomina"]   
        ProductoActivo=fila["ProductoActivo"]
        cursor.execute("""INSERT INTO DimProductos (Nombre_Producto, Categoria,Precio_Producto,Comision,SaldoMinimo,RequiereNomina,ProductoActivo) VALUES(?,?,?,?,?,?,?)""", Nombre, Categoria,Precio,Comision,SaldoMinimo,RequiereNomina,ProductoActivo)
    conexion.commit()

except Exception as ex:
    print(ex)

finally:
    conexion.close()
    print("conexion cerrada")