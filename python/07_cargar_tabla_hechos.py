import pandas as pd
import numpy as np
import pyodbc
from datetime import datetime, timedelta
from pathlib import Path

directorio_base = Path(__file__).parent
carpeta = directorio_base.parent/ 'data_raw'

rng= np.random.default_rng()

registros= []
columnas= ('IDCliente',
            'IDProducto',
            'IDSucursal',
            'FechaSolicitud',
            'Apertura',
            'FechaApertura',
            'Integracion',
            'FechaIntegracion',
            'Cancelado',
            'FechaCancelacion',
            'Estatus')
            
try:

    conexion= pyodbc.connect('DRIVER={SQL SERVER};Server=DESKTOP-41LT9TC;Database=BankCommercialAnalytics;Trusted_Connection= yes')
    print("conexion exitosa")
    cursor = conexion.cursor()
    for x in range (1000):
        sumar_fecha = rng.integers(low = 1, high = 40, size = 1)[0].item()
        sumar_cancelacion = rng.integers(low= 1, high= 3650, size= 1)[0].item()
        IDCliente=cursor.execute("""Select IDCliente FROM Dimclientes order by newid()""").fetchone()[0]
        IDProducto=cursor.execute("""Select IDProducto FROM DimProductos order by newid()""").fetchone()[0]
        IDSucursal= cursor.execute(""" Select IDSucursal FROM DimSucursales order by newid()""").fetchone()[0]
        FechaSolicitud=cursor.execute("""Select Fecha FROM DimFechas order by newid()""").fetchone()[0]
        FechaSolicitud= pd.to_datetime(FechaSolicitud)
        Apertura= bool(rng.choice([True, False], p=[0.83, 0.17]))
        if Apertura:
            FechaApertura = FechaSolicitud + timedelta(days= sumar_fecha)
            Integracion= bool(rng.choice([True, False], p=[0.90, 0.10]))
            if Integracion:
                FechaIntegracion = FechaApertura + timedelta(days= sumar_fecha)
                Cancelado= bool(rng.choice([True, False], p=[0.22, 0.78]))
                if Cancelado:
                    FechaCancelacion= FechaIntegracion + timedelta(days= sumar_cancelacion)
                else:
                    Cancelado= False
                    FechaCancelacion= None
            else:
                FechaIntegracion = None
                Integracion = False
                FechaCancelacion= None
                Cancelado = False
        else:
            FechaApertura= None
            Apertura = False
            FechaIntegracion = None
            Integracion = False
            FechaCancelacion= None
            Cancelado = False
        Estatus= cursor.execute("""Select ProductoActivo FROM DimProductos where IDProducto = ?""", IDProducto).fetchone()[0]
        registros.append([IDCliente,
            IDProducto,
            IDSucursal,
            FechaSolicitud,
            Apertura,
            FechaApertura,
            Integracion,
            FechaIntegracion,
            Cancelado,
            FechaCancelacion,
            Estatus])
        
        cursor.execute(""" Insert into TablaHechos (IDCliente, IDProducto, IDSucursal,FechaSolicitud,Apertura,FechaApertura,Integracion,FechaIntegracion,Cancelado,FechaCancelacion,Estatus) VALUES(?,?,?,?,?,?,?,?,?,?,?)""", IDCliente, IDProducto, IDSucursal,FechaSolicitud,Apertura,FechaApertura,Integracion,FechaIntegracion,Cancelado,FechaCancelacion,Estatus)
    TablaHechos= pd.DataFrame(registros, columns= columnas)
    TablaHechos.to_csv(carpeta/'04_Tabla_hechos.csv')
    conexion.commit()

except Exception as ex:
    print(ex)

finally:
    conexion.close()
    print("conexion cerrada")
