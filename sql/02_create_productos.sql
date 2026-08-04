USE BankCommercialAnalytics 
GO
CREATE TABLE DimProductos(
IDProducto INT IDENTITY NOT NULL PRIMARY KEY,
Nombre_producto VARCHAR NOT NULL,
Precio_producto  FLOAT NOT NULL
);