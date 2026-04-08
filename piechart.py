import matplotlib.pyplot as k
import numpy

score = numpy.array([10,20,30])
students = numpy.array(['Derrick','Mark','Ferdinand'])

k.xlabel('score')
k.ylabel('students')

k.title('ISBAT UNIVERSITY PIECHART SHOWING STUDENTS')


k.pie(score)
k.show()