import numpy as np
sun_fran=np.genfromtxt('temperature.csv',delimiter=',',skip_header=1,usecols=3)
#print(sun_fran)
#print(temp_mean)
sun_f=np.isnan(sun_fran)
# print(sum(tp_m))
sun=np.where (sun_f,np.nanmean(sun_fran),sun_fran)

new_mean=np.mean(sun)
print(sun)
print(len(sun_fran))
print(len(sun))

print(new_mean)
#print(len(np.isnan(sun)))
