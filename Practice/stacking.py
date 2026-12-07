import numpy as np

      #Array stacking (1.vartiacl stack , 2. horizantal stack) stack=marge(+) korby
a=np.array([10,20,30,40])
b=np.array([5,15,25,35])
vstk=np.vstack((a,b)) #vartical stack 
print(vstk)
hstk=np.hstack((a,b)) #horizantal stack
print(hstk)

                # split (1.vartical split 2.horizantal split)
#vsplit=np.vsplit(ari,3)
#print(vsplit)
h_split=np.hsplit(ari,5)
print(h_split)
