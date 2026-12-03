a=int(input("enter n to divide by 10 : "))

try:
  print(10/a)
except Exception as e:
  print(f"error occur as {e}")
else:
  print("good there is no exception")
finally:
  print("i will always run")
print("flow is running good")





