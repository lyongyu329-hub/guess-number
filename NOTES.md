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

## 2026-12-24

### 1. VS Code 提示"是否创建虚拟环境"
- 现象：pip install pytest 后弹窗，建议用 venv 隔离依赖
- 决定：暂时不建。只有一个项目、一个依赖，全局安装足够
- 认识：虚拟环境是"多个项目依赖打架"时才需要的东西

### 2. 故意改错断言，看测试失败的样子
- 现象：1 failed, 3 passed
- 读法：`-` 后面是期望值，`+` 后面是实际值；再看 `文件:行号`
- 认识：见过红灯，才知道测试真的在检查

### 3. git push 超时 / Connection was reset
- 原因：网络被干扰，不是 Git 配置问题
- 结论：commit 在本地永远是安全的，push 只是"还没上"

## 2026-12-25

### 1. .coverage 被提交进了仓库
- 线索：git show --stat 里出现 `Bin 0 -> 53248 bytes`
- 原因：pytest-cov 生成的二进制数据文件，没在 .gitignore 里
- 解决：`git rm --cached .coverage`（移出版本库、保留本地文件），再加进 .gitignore

### 2. 覆盖率 27% → 46%，到不了 100%
- 剩下的 Missing 全是 main() 里的 input / print
- 认识：覆盖率是探照灯，不是 KPI；交互层留给人工测试

### 3. 排行榜：换了数据结构，逻辑反而简单了
- 旧：`{"best": 5}`，比较用 `if used < best`
- 新：`{"top": [3, 5, 7]}`，一行 `sorted(scores + [used])[:3]`
- 旧存档兼容：读到 "best" 键就转成 `[best]`

### 4. 开了梯子，git push 还是超时
- 现象：浏览器能访问 GitHub，git 仍然 Could not connect
- 原因：Clash 开的是"系统代理"，浏览器会读，Git 的 libcurl 不读
- 解决：临时给 Git 指代理
  `git -c http.proxy=http://127.0.0.1:7897 -c https.proxy=http://127.0.0.1:7897 push`
- 教训："别的程序能用"不等于"这个程序能用"，要看它走哪条路

### 5. git push] 多了个方括号
- 现象：git: 'push]' is not a git command
- 原因：复制时把符号一起带上了
- 解决：命令里除了引号不要带别的符号