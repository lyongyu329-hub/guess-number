import json
import random

LIMIT = 7
SCORE_FILE = "scores.json"


def load_best():
    """读取历史最好成绩；没有记录时返回 None"""
    try:
        with open(SCORE_FILE, encoding="utf-8") as f:
            data = json.load(f)
        return data.get("best")
    except FileNotFoundError:
        return None
    except json.JSONDecodeError:
        return None


def save_best(best):
    """把最好成绩写入文件"""
    with open(SCORE_FILE, "w", encoding="utf-8") as f:
        json.dump({"best": best}, f, ensure_ascii=False, indent=2)


def check_guess(guess, answer):
    """比较猜测与答案，返回提示文字"""
    if guess > answer:
        return "大了"
    elif guess < answer:
        return "小了"
    else:
        return "对了"


def main():
    answer = random.randint(1, 100)
    used = 0
    best = load_best()

    if best is None:
        print("还没有历史成绩，这是你的第一局。")
    else:
        print(f"历史最好成绩：{best} 次，来打破它。")

    while used < LIMIT:
        raw = input(f"第 {used + 1} 次，猜一个 1 到 100 的数字：")

        try:
            guess = int(raw)
        except ValueError:
            print("这不是整数，这次不算，请重新输入。")
            continue

        if guess == 0:
            print("已退出。")
            break

        used += 1

        result = check_guess(guess, answer)
        if result == "对了":
            print(f"对了！你只用了 {used} 次")
            if best is None or used < best:
                save_best(used)
                print("新纪录！")
            else:
                print(f"历史最好成绩是 {best} 次")
            break
        else:
            print(result)
    else:
        print(f"{LIMIT} 次机会用完了，答案是 {answer}")


if __name__ == "__main__":
    main()