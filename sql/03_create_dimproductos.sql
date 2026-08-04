use BankCommercialAnalytics;
Go
ALTER TABLE  DimProductos
ADD Categoria Varchar(50) not null,
Comision decimal(10,2) not null,
SaldoMinimo decimal (10,2) not null,
RequiereNomina bit not null, 
Activo bit not null; 
