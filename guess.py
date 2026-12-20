import random
LIMIT = 7
answer = random.randint(1,100)
used = 0

while used < LIMIT:
  guess =int(input(f"第{used + 1}次，猜一个1到100的数字："))
  used +=1
  if guess >answer:
    print("大了")
  elif guess <answer:
    print("小了")
  else:
    print("对了")
    break
else:
  print(f"{LIMIT}机会用完了，答案是{answer}")  