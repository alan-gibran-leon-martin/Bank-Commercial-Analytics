
1. Objetivo del negocio.
	Resumir los datos de crecimiento de productos, las cuentas canceladas y aperturadas así como el tiempo de integracion, por medio de analisis descriptivos, para poder generar una proyección del siguiente trimestre.

2. Preguntas que responderá el dashboard.
	2.1 ¿Cuántas cuentas se abren por mes?
	2.2 ¿Cuántas se cancelan?
	2.3 ¿Qué productos tienen mayor crecimiento?
	2.4 ¿Cuánto tarda una cuenta en integrarse?
	2.5 ¿Cuál es la proyección de aperturas para el siguiente trimestre?

3. Tablas que crees que necesitarás.
	DimProductos
		IDproductos
		nombre producto
		precio_producto
	DimClientes
		IDclientes
		Cliente
		Edad
		SegmentoComercial
		Estado
		Region	
		Sexo
	DimSucursales
		IDsucursal
		Sucursal
		Estado
		Region
	DimFecha
		Fecha
		Año
		Trimestre
		Mes
		Dia
	DimEstatus
		IDEstatus
		Estatus
	Tablahechos
		IDcuenta
		IDclientes
		IDproductos
		IDsucursal
		IDEstatus
		FechaSolicitud
		FechaApertura
		FechaIntegracion
		FechaCancelacion
		
4. KPIs que mostrarás.
	Cuentas abiertas
	Cuentas canceladas
	Productos más cancelados
	Productos con mayor crecimiento
	Tiempo de integración
	Tasa de cambio en crecimiento de productos
	Tasa de cambio de apertura de cuentas
	Tiempo promedio para integracion
5. Usuarios.
	Gerentes de sucursal, administrativos, directivos.

6. Alcance. 
	Analizar aperturas, cancelaciones, tiempos de integracion y crecimiento de productos
	Generar estadisticos descriptivos de los datos obtenidos sobre aperturas, cancelaciones, tiempos de integracion y crecimiento de productos en sucursales
	Generar proyección trimestral de aperturas de cuenta
	Mostrar la información de los KPI´s por medio de graficos y tarjetas informativas

7. Supuestos.
	Los datos estan completos y son únicos
	Las sucursales conocen y usan el formato oficial para registrar información
	Toda la información es verdadera
	Las sucursales actualizan la información de estatus y ventas

8. Limitaciones
	La información depende por completo de los registros historicos de ventas y crecimiento de las sucursales, por lo que no modifica la información, depende por completo de la calidad de la información aportada.
	La proyección es una inferencia estadistica con un grado de error conocido, por lo que no se garantiza que el resultado del modelo tenga un 100% de exactitud, ni garantiza que información no contemplada en este proyecto pudiera generar un resultado distinto.
	Este proyecto resume, resalta información relevante y describe KPI´s pero no genera un plan de acción de forma directa ni da pautas sobre las acciones a tomar.
	

