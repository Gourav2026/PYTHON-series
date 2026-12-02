import random

num=random.randint(1,10)

tries=0
while True:
  guess=int(input("enter number between 1 to 10 : "))
  if guess==num:
    tries +=1
    print(f"your guessed number was correct with {tries} try")
  elif guess>tries:
    tries+=1
    print("guess little less")
  elif guess<num:
    tries+=1
    print("guess little more")
     
  
  else:
    tries +=1
    print("your gessed number was wrong")