# 猜数字游戏

一个命令行猜数字小游戏，用来练习 Python 基础、异常处理与 Git 工作流。

## 玩法

程序随机生成 1~100 的整数，你有 7 次机会猜中它。

## 运行

需要 Python 3.6 或更高版本。

python guess.py

## 功能

- 每次运行随机生成答案
- 提示"大了 / 小了"，猜中显示用了多少次
- 7 次机会上限，用完后公布答案
- 非法输入（如 `abc`、`3.5`）不会崩溃，且不消耗次数

## 用到的知识点

- `while` / `break` / `while...else`
- `input()` 与 `int()` 的类型转换
- `try / except ValueError` 异常处理
- f-string 字符串格式化

## 踩坑记录

见 [NOTES.md](NOTES.md)
