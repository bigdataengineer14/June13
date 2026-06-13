# s1="python with spark"
# words=s1.split()
# print(words)


from pyspark import SparkContext, SparkConf

conf=SparkConf().setAppName("First Spark application") \
   .setMaster("local[4]")

sc=SparkContext(conf=conf)
rdd1 = sc.textFile("C:/Users/bigda/Desktop/sample.txt")
# # rdd2 = rdd1.map(lambda x :x.split())
# rdd2 = rdd1.flatMap(lambda x :x.split())
# print(rdd2.collect())
# rdd3 = rdd2.map(lambda x :(x,1))
# print(rdd3.collect())
# rdd4=rdd3.reduceByKey(lambda x,y: x+y)
# result=rdd4.takeSample(5)
# print(result)
# for i in result:
#    print(i)

# output=rdd1.flatMap(lambda x:x.split()) \
#    .map(lambda x: (x,1)) \
#    .reduceByKey(lambda a, b: a+b) \
#    .collect()
# for x in output:
#    print(x)

# with open("C:/Users/bigda/Desktop/employee.txt", "w") as f:
#    for i in range(1, 1001):
#       f.write(f"Employee{i}\n")

# sample_rdd=sc.parallelize([10,20,30,40,50,60,48,9,34,23])
# print(sample_rdd.take(5))
# print(sample_rdd.takeOrdered(3))
# print(sample_rdd.top(5))
# print(sample_rdd.sample(False, 0.5).collect())
# print(sample_rdd.takeSample(True, 5, 100))
#
# emp_rdd = sc.textFile("C:/Users/bigda/Desktop/employee.txt")
# print(emp_rdd.take(5))
# print(emp_rdd.sample(False, 0.2).collect())
# print(emp_rdd.takeSample(False, 5))
#
# output=rdd1.flatMap(lambda x:x.split()) \
#    .map(lambda x: (x,1)) \
#    .groupByKey().mapValues(list) \
#    .collect()
# print(output)
#
# output=rdd1.flatMap(lambda x:x.split()) \
#    .map(lambda x: (x,1)) \
#    .groupByKey().mapValues(sum) \
#    .collect()
# print(output)

output=rdd1.flatMap(lambda x:x.split()) \
   .map(lambda x: (x,1)) \
   .reduceByKey(lambda a, b: a+b)
   # .collect()
# print(output)
reversed_rdd=output.map(lambda x : (x[1], x[0]))
sorted_rdd= reversed_rdd.sortByKey(ascending=False)
print(sorted_rdd.take(1))

reversed_rdd1= sorted_rdd.map(lambda x : (x[1], x[0]))
print(reversed_rdd1.take(5))

sorted_rdd2=output.sortBy(lambda x : x[1], False)
print(sorted_rdd2.take(1))

