n=int(input("enter num "))
even=0
odd=0
for i in range(1,n+1):
  if i%2==0:
    even+=i
  else:
    odd+=i

print(f"sum of even no is {even} and ood is {odd}")


m=int(input("enter n to check prime or not : "))
count =0
for i in range(1,m+1):
  if m%i==0:
    count+=1
print(count)
if count==2:
  print(f"{m} is prime number")
else:
    print(f"{m} is not a prime number")