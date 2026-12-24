# 踩坑记录

## 2026-12-20

### 1. 改了代码不生效
- 现象：加了 while，程序还是只跑一次
- 原因：VS Code 里没按 Ctrl+S，改动只在编辑器内存里，磁盘上还是旧文件
- 解决：开启自动保存（文件 → 自动保存）

### 2. break 缩进错层
- 现象：程序只问一次就退出
- 原因：break 和 if 平级，属于循环体，每轮都被执行
- 解决：把 break 缩进到 else 块内部

### 3. git config 参数少了空格
- 现象：提交时仍报 unable to auto-detect email
- 原因：`user.email"xxx"` 粘在一起，Git 把它当成一个无效的配置名，且不报错
- 解决：参数之间加空格；用 `git config --global --list` 验证

### 4. 把 --oneline 打成了 --online
- 现象：fatal: unrecognized argument
- 原因：拼写
- 解决：one line → oneline
## 2026-12-21

### 1. commit 报 nothing to commit
- 现象：以为改完了，提交却提示 working tree clean
- 原因：代码根本没加进去（或者没保存）
- 教训：clean 不是错误，是 Git 在说"你没有新东西"

### 2. 多了一个 break
- 现象：代码没报错，但有两个连续的 break
- 原因：编辑时重复粘贴
- 教训：死代码不报错，但会误导读代码的人

### 3. 合并后 README 过时了
- 现象：功能加了两条，README 还是旧的
- 教训：功能变了当天改文档，否则文档会"说谎"