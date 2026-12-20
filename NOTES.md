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