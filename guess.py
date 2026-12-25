import json
import random

LIMIT = 7
SCORE_FILE = "scores.json"


def load_scores():
    """读取历史成绩列表（升序，越少越好）；没有记录或读不出来返回 []"""
    try:
        with open(SCORE_FILE, encoding="utf-8") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

    if "top" in data:                 # 新格式
        return data["top"]
    if "best" in data:                # 旧格式：{'best': 5} → [5]
        return [data["best"]]
    return []


def save_scores(scores):
    """把成绩列表写入文件"""
    with open(SCORE_FILE, "w", encoding="utf-8") as f:
        json.dump({"top": scores}, f, ensure_ascii=False, indent=2)


def add_score(scores, used):
    """把一次成绩加入榜单，返回新的榜单（升序、只留前 3）"""
    return sorted(scores + [used])[:3]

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
    scores = load_scores()

    if scores:
        print(f"历史前 3 名：{scores}")
    else:
        print("还没有历史成绩，这是你的第一局。")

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
            scores = add_score(scores, used)
            save_scores(scores)
            print(f"新成绩 {used} 次已记录，当前前 3 名：{scores}")
            break
        else:
            print(result)
    else:
        print(f"{LIMIT} 次机会用完了，答案是 {answer}")


if __name__ == "__main__":
    main()