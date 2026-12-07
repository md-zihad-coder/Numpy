import numpy as np
ari=np.array([[2,3,45,5,9],
              [3,4,5,5,88],
             [60,30,20,10,70]])
print(ari[::,3])    #3 number index column print 
print(ari[2:]) #2 number index Row print
print(ari[1::,3:4]) # middle column

