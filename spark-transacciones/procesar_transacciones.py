from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum

# Punto de entrada de Spark para esta aplicacion.
spark = SparkSession.builder.appName("TransaccionesPorRegion").getOrCreate()

# Archivo CSV de entrada.
csv_file = "data/transacciones.csv"

# Cargar CSV con encabezados e inferencia de esquema.
df = spark.read.csv(csv_file, header=True, inferSchema=True)

# Asegurar que monto sea numerico y sumar por region.
resultado_df = (
    df.withColumn("monto", col("monto").cast("double"))
      .groupBy("region")
      .agg(spark_sum("monto").alias("total_monto"))
      .orderBy("region")
)

# Mostrar resultado final en consola.
resultado_df.show(truncate=False)

# Cerrar sesion de Spark.
spark.stop()
