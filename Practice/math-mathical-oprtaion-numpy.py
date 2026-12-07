import numpy as np 
        #math mathical oprtaion
m=np.array([10,20,30,-40,50])
print(m*3)
mt=np.array([1,2,3,4])
mt2=np.array([4,5,6,7])
print(mt*2)       #Multiply
print(mt-5)   #subtrication
print(mt+10)       #additon
print(mt/5)   #Division
sq=np.square(mt)
root=np.sqrt(mt)
print(sq)
print(root)
print(np.sin(mt)) 

p=np.array([2,3,4])
q=np.array([5,6,7])
print(np.add(p,q))
print(np.subtract(p,q))
print(np.multiply(p,q))
print(np.divide(p,q))

r=np.divide(p,q)
print(r)
r=np.dot(p,q)  # p ar q k multiply kroca kora oi vle gula add(+) krca
print(r)
print(ari) #bsic array 
m=(ari.T) # trasposed arry (row colum hoby colum row)
print(m)
print(np.sum(ari))
print(np.sum(ari.T))

#static funcation
print(np.mean(ari))  #mean=(a+b+c+d....)/n
print(np.median(ari)) #median=(m+n)/2
print(np.std(ari)) #standret=root((squre(x-mean))/n)
print(np.max(ari))
print(np.min(ari))
