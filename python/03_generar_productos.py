import pandas as pd
import numpy as np
from pathlib import Path

directorio_base = Path(__file__).parent
carpeta = directorio_base.parent/ 'data_raw'

#Diccionario
diccionario = pd.read_csv(carpeta/"DiccionarioProductos.csv")

#Base de datos
columnas= ["Nombre", "Categoria","Precio" ,"Comision","SaldoMinimo","RequiereNomina","ProductoActivo"]
df= pd.DataFrame(columns= columnas)
df.to_csv('C:\\Users\\LENOVO\\OneDrive\\Desktop\\Bank_Comercial_Analytics\\data_raw\\03_productos.csv')
listaproductos = []
#Semilla
rng= np.random.default_rng()

#Funciones aleatorias (esta hay que moverla para cuando se quiera crear la tabla de hechos, esta no va a qui)
for x in range (1000):
    idproductosdiccionario = rng.integers(low= 1, high= 64, size = 1)
    nombre= diccionario["Nombre"][idproductosdiccionario[0]]
    categoria = diccionario["Categoria"][idproductosdiccionario[0]]
    precio= diccionario["Precio"][idproductosdiccionario[0]]
    comision= diccionario["Comision"][idproductosdiccionario[0]]
    saldominimo=diccionario["SaldoMinimo"][idproductosdiccionario[0]]
    requierenomina= diccionario["RequiereNomina"][idproductosdiccionario[0]]
    productoactivo=diccionario["ProductoActivo"][idproductosdiccionario[0]]
    listaproductos2 = [nombre, categoria, precio, comision, saldominimo, requierenomina, productoactivo]
    df.loc[len(df)] = listaproductos2

df.to_csv(carpeta/"03_productos.csv")