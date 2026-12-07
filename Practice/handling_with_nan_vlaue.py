#handling nan vlaue
import numpy as np 
t=np.array([10,20,30,np.nan,40,60])
print(np.isnan(t))
arr = np.array([10, np.nan, 20, np.nan, 5])
a=np.isnan((arr))
print(a)
total_sum=np.sum(a)
print(total_sum)
clen_ar=arr[~np.isnan(arr)]
print(clen_ar)
print(np.max(clen_ar))
print(np.nanmax(arr))
