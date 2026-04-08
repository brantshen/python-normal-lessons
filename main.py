import numpy
from numpy import random
# v = numpy.array([[[['Tom', 'Bob', 'Sarah', 'Rose'], [1,2,3,4], ['Microsoft', 'Apple', 'Samsung', 'Nintendo'], ['Uptown', 'Downtown', 'Kololo', 'Munyonyo']]]])
# print(v)
# print(type(v))
# print(v.ndim)
# print(v.shape)

star = random.choice([3,4,9,6], p=[0.1,0.3,0.4,0.2], size=[3,6])
print(star)

n = numpy.array([1,2,3,4,5,6,7])
print(n)
random.shuffle(n)
print(n)