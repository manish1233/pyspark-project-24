# create spark session
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("pyspark_demo").getOrCreate()  
#create sample data frame
data = [("James", "Smith", "USA", "CA"),
        ("Michael", "Rose", "USA", "NY"),
        ("Robert", "Williams", "USA", "CA"),
        ("Maria", "Jones", "USA", "FL")]
columns = ["firstname", "lastname", "country", "state"]
df = spark.createDataFrame(data, schema=columns)

# show data frame    
df.show()                                           




                 


