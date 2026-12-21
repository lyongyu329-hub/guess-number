# 猜数字游戏

一个命令行猜数字小游戏，用来练习 Python 基础、异常处理与 Git 工作流。

## 玩法

程序随机生成 1~100 的整数，你有 7 次机会猜中它。
你的最好成绩会保存在本地，下次打开依然有效。
## 运行

需要 Python 3.6 或更高版本。

python guess.py

## 功能

- 每次运行随机生成答案
- 提示"大了 / 小了"，猜中显示用了多少次
- 7 次机会上限，用完后公布答案
- 非法输入（如 `abc`、`3.5`）不会崩溃，且不消耗次数
- 记录历史最好成绩，保存在 `scores.json`
- 输入 `0` 可随时退出

## 用到的知识点

- `while` / `break` / `while...else`
- `input()` 与 `int()` 的类型转换
- `try / except ValueError` 异常处理
- f-string 字符串格式化
- `open()` 与 `with` 上下文管理器
- `json.dump` / `json.load` 数据持久化
- `try / except FileNotFoundError`
- `or` 的短路求值

## 数据文件

游戏结束后会在同目录生成 `scores.json` 保存最好成绩。
该文件属于运行时数据，已在 `.gitignore` 中排除，不会进入版本库。

## 踩坑记录

见 [NOTES.md](NOTES.md)
