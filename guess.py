import random

LIMIT = 7
answer = random.randint(1,100)
used = 0

while used < LIMIT:
  raw = input(f"第{used + 1}次，猜一个1到100的数字：")
  
  try:
    guess = int(raw)
  except ValueError:
    print("这不是整数，这次不算，请重新输入。")
    continue
  
  used +=1

  if guess >answer:
    print("大了")
  elif guess <answer:
    print("小了")
  else:
    print(f"对了!你只用了{used}次")
    break
else:
  print(f"{LIMIT}机会用完了，答案是{answer}")  