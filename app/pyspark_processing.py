from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("JobCount").getOrCreate()

df = spark.read.csv("hdfs:///linkedin-data/linkedin_job_postings.csv", header=True)

result = df.groupBy("job_location").count()

result.write.mode("overwrite").parquet("hdfs:///output/job_location_count")