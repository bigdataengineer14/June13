# from pyspark.sql import SparkSession
#
# spark = SparkSession.builder \
# .master("local[*]") \
# .appName("Test") \
# .getOrCreate()
# spark.range(2).show()

# from pyspark import SparkContext
# sc=SparkContext()
# rdd=sc.parallelize([1,2,3,4,5,6])
# print(rdd.collect())
#
# from pyspark.sql import SparkSession
# spark = SparkSession.builder.getOrCreate() #appName("RDD Example").master("local[4]")
# sc=spark.sparkContext
# rdd1=sc.parallelize([10,20,30,40,60])
# result=rdd1.collect()
# for n in result:
#     print(n)

# text_rdd = sc.textFile("C:/Users/bigda/Desktop/employee.txt", minPartitions=4)
# print(text_rdd.getNumPartitions())
# print(text_rdd.glom().collect())
# rdd2= text_rdd.filter(lambda x: len(x) > 4)
# rdd3=rdd2.map(lambda x : (x,1))  # (Deepesh,1)
# rdd4 = rdd3.reduceByKey(lambda a, b: a+b, 2)
# print(rdd4.getNumPartitions())
# print(rdd4.glom().collect())
# rdd4.saveAsTextFile("C:/Users/bigda/Desktop/Output")

from pyspark import SparkContext, SparkConf

conf1=SparkConf().setAppName("First Spark application") \
   .setMaster("local[*]") \
   # .set("spark.executor.memory", "2g") \ # here in local these settings are meaningless
   #  .set("spark.executor.cores", "4") \  # in cluster mode these settings work as expected
   #  .set("spark.executor.instances", "2") # 2 executor, each with 2GB Ram and 4 cores

sc=SparkContext(conf=conf1)
rdd=sc.parallelize([1,2,3,4,5,6])
print(rdd.collect())
#
from pyspark.sql import SparkSession
spark = SparkSession.builder.config(conf=conf1).getOrCreate() #appName("RDD Example").master("local[4]")
sc=spark.sparkContext
rdd1=sc.parallelize([10,20,30,40,60])
result=rdd1.collect()
for n in result:
    print(n)

from pyspark import SparkContext, SparkConf

conf1=SparkConf().setAppName("First Spark application") \
   .setMaster("local[4]")

sc=SparkContext(conf=conf1)
rdd1 = sc.textFile("C:/Users/bigda/Desktop/employee.txt", minPartitions=2)
rdd2= rdd1.filter(lambda x: len(x) > 4)
rdd3=rdd2.map(lambda x : (x,1))
rdd4 = rdd3.reduceByKey(lambda a, b: a+b, 2)

print(rdd4.toDebugString().decode()) # to view execution plan of Spark
print(rdd4)
print(rdd4.collect())
rdd5=rdd4.map(lambda x :(x[0], x[1]+5))
rdd6=rdd5.groupByKey()
rdd6.collect()
input("enter the value ")





































