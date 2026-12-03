

a=(2,3,4,5,6,7,3,2,0)
print(type(a))
print(a)
 # a[0]=90 #can't reassign. // said tro be immutable

b=(1,1,1,11,3,3,3,3)
print(b) # can have duplicate
print(b[0],b[1],b[2]) # having index in ordered
#finding index of first occurence
index=b.index(3)
print(index) #4
count=b.count(1)
print(count)

c=(12,34.5,"gourav",True,print())

print(c) #heterogeneous in nature

"""traversing"""
for i in c:
  print(i)


