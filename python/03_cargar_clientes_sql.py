import pyodbc
import pandas as pd
from pathlib import Path

directorio_base = Path(__file__).parent
carpeta = directorio_base.parent/ 'data_raw'

df= pd.read_csv(carpeta/'02_clientes.csv')
df= pd.DataFrame(df)
print(df.count())

try:
    # Opción 1: Usar doble barra invertida
    conexion = pyodbc.connect('DRIVER={SQL Server};SERVER=DESKTOP-41LT9TC;DATABASE=BankCommercialAnalytics;Trusted_Connection=yes')
    print("CONEXION EXITOSA")
    cursor= conexion.cursor()
    for indice, fila in df.iterrows():
        Nombre =fila['Nombre']
        Estado=fila['Estado']
        Region=fila['Region']
        Edad=fila['Edad']
        Sexo=fila['Sexo']
        Segmento=fila['Segmento']
        cursor.execute("""INSERT INTO Dimclientes (Nombre,Estado,Region,Edad,Sexo,Segmento) VALUES(?,?,?,?,?,?)""",Nombre,Estado,Region,Edad,Sexo,Segmento)
    conexion.commit()

except Exception as ex:
    print(f"No, lo siento: {ex}")

finally:
    conexion.close()
    print("Conexion cerrada")