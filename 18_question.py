
"""finding postive and negative"""

a=[-2,34-19,6,7,0,-9,1,8,-23]
print("positive num are")
for i in range(len(a)):
  if a[i]>=0:
    print(a[i])

print("negative num are")
for i in range(len(a)):
  if a[i]<0:
    print(a[i])



"""avg oflist"""
print("finding avg of list")
l=[12,34,16,7,8,25,18]
sum=0
for i in l:
  sum+=i
print("average of given list is : ",sum/len(l))

"""findinf greatest with its index"""

k=[12,34,56,78,23,90,34]
greatest=k[0]
index=0
for i in range(len(k)):
  if k[i]>greatest:
    greatest=k[i]
    index=i
print(f"greatest element in list is {greatest} in index {index}")


"""finding second ggreatest"""
k=[12,34,56,78,23,90,34]
greatest=k[0]
second=k[0]
for i in range(len(k)):
  if k[i]>greatest:
    second=greatest
    greatest=k[i]
  
print(f"second greatest element in list is {second} ")


"""check list is sorted or not"""

k=[1,2,3,4,5,6,7,8,9,10]
for i in range(len(k)-1):
  if k[i]<k[i+1]:
    continue
     
  else:
    print("list is not sorted")
    break
else:
   print("list is sorted")
