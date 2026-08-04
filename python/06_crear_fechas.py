
import pandas as pd
from datetime import datetime
import pyodbc

fecha_inicio= datetime(2016, 1, 1)
fecha_final= datetime(2026,12,31)

indice_de_fechas= pd.date_range(start= fecha_inicio,end=fecha_final, freq= 'D')

#Creacion de datos fecha
DimFecha= pd.DataFrame({
    'Fecha': indice_de_fechas,
    'Año':indice_de_fechas.year,
    'Trimestre': indice_de_fechas.quarter,
    'Mes': indice_de_fechas.month,
    'NombreMes': indice_de_fechas.month_name(),
    'Semana': indice_de_fechas.isocalendar().week,
    'Dia': indice_de_fechas.day,
    'NombreDia': indice_de_fechas.day_name(),
    'EsFinSemana': indice_de_fechas.dayofweek.isin([5,6])
})

#Conexion con SQL Server

try:
    conexion= pyodbc.connect('Driver={SQL SERVER};SERVER=DESKTOP-41LT9TC;DATABASE=BankCommercialAnalytics;Trusted_Conection= yes')
    print("conexion exitosa")
    cursor= conexion.cursor()
    for indice, fila in DimFecha.iterrows():
        Fecha = fila['Fecha']
        Año = fila['Año']
        Trimestre= fila['Trimestre']
        Mes= fila['Mes']
        NombreMes= fila['NombreMes']
        Semana= fila['Semana']
        Dia= fila['Dia']
        NombreDia= fila['NombreDia']
        EsFinSemana= fila['EsFinSemana']
        cursor.execute("""INSERT INTO DimFechas (Fecha, Año, Trimestre, Mes, NombreMes, Semana, Dia, NombreDia, EsFinDeSemana) VALUES(?,?,?,?,?,?,?,?,?)""", Fecha, Año, Trimestre, Mes, NombreMes, Semana, Dia, NombreDia, EsFinSemana)
    conexion.commit()

except Exception as ex:
    print(ex)

finally:
    conexion.close()
    print('Conexion cerrada')

