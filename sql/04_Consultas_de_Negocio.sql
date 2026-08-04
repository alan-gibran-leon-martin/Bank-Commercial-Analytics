use BankCommercialAnalytics;
go

--Conteo de cuentas aperturadas y canceladas periodo 2016 a 2027
Select 
sum(case when Apertura = 1 then 1 else 0 end) as CuentasAperturadas,
sum(case when Apertura= 0 then 1 else 0 end) as Cuentas_Noaperturadas
from TablaHechos ;
-- Tiempo promedio de integración de cuentas.
Select AVG(datediff(day,FechaApertura, FechaIntegracion ) ) as Promedio_Integracion
FROM TablaHechos
where FechaIntegracion is not null and  FechaApertura is not null;
--Numero de aperturas por mes
Select  
month(FechaApertura) as Mes, 
count(Apertura) as Numero_Cuentas
from TablaHechos
where Apertura = 1 
group by MONTH(FechaApertura)
order by MONTH(FechaApertura) asc; 
--Numero de aperturas por mes y año
Select
YEAR(FechaApertura) as Año,
MONTH(FechaApertura) as Mes,
count(Apertura) as Cuentas_Abiertas
from TablaHechos
where Apertura= 1
group by YEAR(FechaApertura), MONTH(FechaApertura) 
order by YEAR(FechaApertura), MONTH(FechaApertura);
--Aperturas por sucursal.
Select
s.IDSucursal,
s.NombreSucursal,
COUNT(h.Apertura) as Cuentas_Abiertas
FROM TablaHechos h join
DimSucursales s
on h.IDSucursal = s.IDSucursal
WHERE h.Apertura = 1
group by s.IDSucursal, s.NombreSucursal 
order by COUNT(h.Apertura) Desc;
--Aperturas por región.
Select
s.Region,
count(h.Apertura) as Cuentas_Abiertas
from DimSucursales s join
TablaHechos h 
on s.IDSucursal = h.IDSucursal
where h.Apertura = 1
Group by s.Region
order by count(h.Apertura) Desc;
--Productos más vendidos.
Select
h.IDProducto,
p.Nombre_producto,
COUNT(h.IDProducto) as Productos_Vendidos
from DimProductos p join 
TablaHechos h 
on h.IDProducto= p.IDProducto
where Apertura = 1
Group by h.IDProducto, p.Nombre_producto
order by COUNT(h.IDProducto) DESC;
--Productos con mayor cancelación.
Select
p.IDProducto,
p.Nombre_producto,
COUNT(p.IDProducto) as Productos_Cancelados
from DimProductos p join
TablaHechos h
on h.IDProducto= p.IDProducto
where Cancelado = 1
Group by p.IDProducto, p.Nombre_producto
Order by COUNT(p.IDProducto) Desc;
--Tiempo promedio de integración por producto.
Select 
p.IDProducto,
p.Nombre_producto,
AVG(Datediff(day,h.FechaApertura,h.FechaIntegracion)) as TiempoPromedio_Integracion
from DimProductos p join
TablaHechos h
on h.IDProducto= p.IDProducto
Where h.FechaIntegracion is not null and h.FechaApertura is not null
Group by p.IDProducto,p.Nombre_producto
Order by AVG(Datediff(day,h.FechaApertura,h.FechaIntegracion)) DESC;
--Top 10 sucursales con más aperturas.
Select top 10
s.IDSucursal,
s.NombreSucursal,
COUNT(h.Apertura) as Cuentas_Abiertas
from DimSucursales s join
TablaHechos h 
on s.IDSucursal = h.IDSucursal
Where h.Apertura = 1
Group by s.IDSucursal, s.NombreSucursal
Order by COUNT(h.Apertura) Desc, s.IDSucursal Desc;
