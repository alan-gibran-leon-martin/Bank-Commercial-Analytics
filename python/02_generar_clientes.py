import pandas as pd
from faker import Faker
import numpy as np
from pathlib import Path
directorio_base = Path(__file__).parent
carpeta = directorio_base.parent/ 'data_raw'

columnas= ["IDCliente", "Nombre", "Estado", "Region","Edad", "Sexo", "Segmento"]
df= pd.DataFrame(columns= columnas)
df.to_csv(carpeta/'02_clientes.csv', index= False, columns= columnas)
fake= Faker("es_Mx")
rng= np.random.default_rng()

#Diccionario de regiones por estado
regiones = {
    "Baja California": "Noroeste",
    "Baja California Sur": "Noroeste",
    "Sonora": "Noroeste",
    "Sinaloa": "Noroeste",
    "Durango": "Noroeste",
    "Chihuahua": "Noreste",
    "Coahuila de Zaragoza": "Noreste",
    "Nuevo León": "Noreste",
    "Tamaulipas": "Noreste",
    "Nayarit": "Occidente",
    "Jalisco": "Occidente",
    "Colima": "Occidente",
    "Michoacán de Ocampo": "Occidente",
    "Puebla": "Oriente",
    "Tlaxcala": "Oriente",
    "Veracruz de Ignacio de la Llave": "Oriente",
    "Aguascalientes": "Centronorte",
    "Guanajuato": "Centronorte",
    "Querétaro": "Centronorte",
    "San Luis Potosí": "Centronorte",
    "Zacatecas": "Centronorte",
    "Distrito Federal": "Centrosur",
    "México": "Centrosur",
    "Morelos": "Centrosur",
    "Hidalgo": "Centrosur",
    "Guerrero": "Suroeste",
    "Oaxaca": "Suroeste",
    "Chiapas": "Suroeste",
    "Campeche": "Sureste",
    "Quintana Roo": "Sureste",
    "Tabasco": "Sureste",
    "Yucatán": "Sureste"
}
#Función reutilizable para la creacion de clientes, solo solicita el numero de clientes que el usuario desea generar
def generar_cliente(repeticiones):
    for x in range (repeticiones):
        IDCliente= x+1
        Nombre= fake.name()
        Estado= fake.state()
        Region= regiones[Estado]
        Edad= rng.integers(low= 18, high= 86, size= 1)[0]
        Sexo= rng.choice(["h", "m"], size=1)[0]
        Segmento= rng.choice(["premier", "advance", "comercial"], size=1)[0]
        datos= (IDCliente, Nombre, Estado,Region, Edad, Sexo, Segmento )
        DFdatos= pd.DataFrame([datos])
        DFdatos.to_csv(carpeta/'02_clientes.csv', mode='a', index=False, header=False )


cliente= generar_cliente (1000)
