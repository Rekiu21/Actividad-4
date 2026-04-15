from pyspark.sql import SparkSession

# Iniciar una SparkSession
spark = SparkSession.builder.appName("TransaccionesPorRegion_SQL").getOrCreate()

# Ruta al archivo CSV de transacciones
csv_file = "data/transacciones.csv"

# Cargar el CSV en un DataFrame de Spark
df = spark.read.csv(csv_file, header=True, inferSchema=True)

# Crear una vista temporal para usar SQL
df.createOrReplaceTempView("transacciones")

# Ejecutar consulta SQL: agrupar por región y sumar montos
resultado_df = spark.sql("""
SELECT region, SUM(monto) AS total_monto
FROM transacciones
GROUP BY region
ORDER BY region
""")

# Mostrar los resultados en la consola
resultado_df.show(truncate=False)

# Detener la SparkSession
spark.stop()
