# TDXLocalKit 网页端 AI 手动 Agent SOP

> 目标：用户不需要完整理解代码和文档，只需要按固定流程合并文件、提交给 AI、替换 AI 输出、运行测试、反馈结果，即可安全连续推进开发。

---

## 0. 核心理念

本项目采用“手动 Agent”模式：

```text
AI 每轮结束输出下一轮需要提交的完整绝对路径文件列表
↓
用户用文件合并软件按列表合并文件
↓
用户把提示词 + 合并文本一次性提交给 AI
↓
AI 自己阅读、判断进度、检查文件、开发、测试说明、文档同步
↓
用户落地代码、运行测试、反馈结果
↓
AI 修复或收尾
↓
AI 更新技术文档、上下文文档、session-log、session summary、next-action
↓
AI 输出下一轮完整绝对路径文件列表
```

用户不负责理解全部代码和文档。

用户只负责：

```text
1. 看 next-action.md；
2. 复制文件列表；
3. 用合并软件合并；
4. 把提示词 + 合并文本发给 AI；
5. 按 AI 输出整体替换文件；
6. 运行 AI 指定命令；
7. 把测试结果反馈给 AI；
8. 替换 AI 输出的技术文档和上下文文档；
9. 保存 session summary；
10. 确认 next-action.md 已包含下一轮文件列表。
```

---

## 1. 每次新开对话前

打开：

```text
E:\AppProject\TDXLocalKit\docs\00-context\next-action.md
```

只看其中三部分：

```text
1. 推荐使用的提示词模式；
2. 下一步唯一动作；
3. 下一轮需要提交的完整绝对路径文件列表。
```

---

## 2. 选择提示词模式

### 2.1 稳妥模式

适合：

```text
1. 新 Phase；
2. 架构相关；
3. 职责边界复杂；
4. 涉及核心模块；
5. 不确定文件是否充分；
6. 希望 AI 先读上下文再确认计划。
```

使用：

```text
TDXLocalKit 手动 Agent 开发任务：稳妥模式
```

特点：

```text
AI 先阅读和确认计划，不会立刻写代码。
```

---

### 2.2 超级一次性模式

适合：

```text
1. 小功能；
2. 修 bug；
3. 补测试；
4. 文档更新；
5. 文件上下文很充分；
6. 希望减少交互。
```

使用：

```text
TDXLocalKit 手动 Agent 开发任务：超级一次性模式
```

特点：

```text
AI 会尝试一次性完成阅读、判断、代码、测试、技术文档影响分析、上下文文档草案、session summary 和下一轮文件列表。
```

---

## 3. 准备文件列表

从：

```text
E:\AppProject\TDXLocalKit\docs\00-context\next-action.md
```

复制：

```text
下一轮需要提交的完整绝对路径文件列表
```

文件列表必须长这样：

```text
E:\AppProject\TDXLocalKit\docs\00-context\project-status.md
E:\AppProject\TDXLocalKit\docs\00-context\ai-handoff.md
E:\AppProject\TDXLocalKit\docs\00-context\task-board.md
E:\AppProject\TDXLocalKit\docs\01-architecture\architecture.md
E:\AppProject\TDXLocalKit\pyproject.toml
E:\AppProject\TDXLocalKit\tdxlocalkit\core\errors.py
```

要求：

```text
1. 每行一个文件；
2. 必须是完整绝对路径；
3. 不使用通配符；
4. 不使用目录路径；
5. 不使用相对路径；
6. 不让用户自行判断。
```

---

## 4. 用文件合并软件生成上下文文本

将文件列表输入你的合并软件。

建议合并软件输出格式：

```text
===== FILE: E:\AppProject\TDXLocalKit\docs\00-context\project-status.md =====

文件内容……

===== END FILE: E:\AppProject\TDXLocalKit\docs\00-context\project-status.md =====


===== FILE: E:\AppProject\TDXLocalKit\tdxlocalkit\core\errors.py =====

文件内容……

===== END FILE: E:\AppProject\TDXLocalKit\tdxlocalkit\core\errors.py =====
```

这样 AI 能明确识别每段内容来自哪个文件。

---

## 5. 新开 AI 对话并一次性提交

提交内容结构：

```text
提示词
+
合并后的文件内容
```

例如：

```text
【粘贴稳妥模式提示词或超级一次性模式提示词】

【粘贴文件合并软件生成的大文本】
```

不要再分多步发送“请先阅读文档”“下面是代码”。

提示词已经包含这些要求。

---

## 6. AI 回复后的处理

### 6.1 如果 AI 说文件不足

AI 必须给出：

```text
E:\AppProject\TDXLocalKit\path\to\missing_file1.py
E:\AppProject\TDXLocalKit\path\to\missing_file2.md
```

你执行：

```text
1. 复制 AI 给出的完整绝对路径文件列表；
2. 用合并软件合并；
3. 发给 AI；
4. 不需要自己判断。
```

如果 AI 没有给绝对路径，你要求它重新输出：

```text
请按规则输出需要补充的完整绝对路径文件列表，每行一个文件，不要使用通配符、目录或相对路径。
```

---

### 6.2 如果 AI 输出执行计划

稳妥模式下，AI 通常会先输出计划。

如果计划合理，你回复：

```text
确认，继续输出完整代码和测试文件。
```

如果你不确定，也可以直接回复：

```text
我无法判断，请你自行按项目文档和实际可见代码判断最优方案，继续输出完整代码和测试文件。
```

---

### 6.3 如果 AI 输出代码

AI 应该按这种格式输出：

```text
文件路径：
E:\AppProject\TDXLocalKit\tdxlocalkit\io\path_resolver.py
```

然后给完整代码。

你执行：

```text
1. 按文件路径找到本地文件；
2. 如果文件不存在就新建；
3. 用 AI 输出的完整内容整体替换；
4. 不要手工局部改；
5. 不需要理解代码。
```

---

## 7. 代码输出后的技术文档影响预判

AI 输出代码后，测试通过前，应同时输出：

```text
本轮技术文档影响预判
```

你只需要检查 AI 是否有这个区块。

应包含：

```text
1. 本轮代码变更；
2. 预计需要更新的技术文档；
3. 测试通过后需要输出完整替换内容的文档；
4. 预计无需更新的技术文档。
```

如果 AI 没有输出，你回复：

```text
请补充本轮技术文档影响预判，必须说明本轮代码影响哪些技术文档、哪些需要更新、哪些无需更新以及原因。
```

---

## 8. 运行测试

AI 会给出命令。通常是：

```bash
cd /d E:\AppProject\TDXLocalKit
pytest
ruff check .
ruff format --check .
```

你复制执行。

---

## 9. 测试失败时

把完整错误日志发给 AI，并使用下面提示词：

```text
测试失败。下面是完整错误日志。

请你：
1. 基于实际可见代码和错误日志分析失败原因；
2. 判断是否需要我补充文件；
3. 如果需要补充文件，请输出完整绝对路径文件列表，每行一个文件；
4. 如果不需要补充文件，请输出需要修改文件的完整替换内容；
5. 不要只给补丁片段；
6. 不要凭推测修改未提供的文件。

错误日志：
```

然后粘贴错误日志。

---

## 10. 测试通过时

回复 AI：

```text
测试已经通过。

请进入完整文档同步和会话收尾阶段。

你必须执行文档同步闭环：

1. 先输出“技术文档影响分析”；
2. 列出本轮代码变更影响到哪些技术文档；
3. 列出必须更新的技术文档；
4. 列出已检查但无需更新的技术文档，并说明原因；
5. 判断是否需要新增或更新 ADR；
6. 对所有需要更新的技术文档，输出完整替换内容；
7. 对所有需要更新的上下文文档，输出完整替换内容；
8. 输出 session-log.md 的完整替换或追加内容；
9. 输出本轮 session summary；
10. 输出 next-action.md 的完整替换内容；
11. 输出下一轮需要提交给 AI 的完整绝对路径文件列表，每行一个文件。

注意：

- 不能只更新 docs\00-context；
- 技术文档必须检查；
- 如果某个必须更新的技术文档原文没有在本轮上下文中提供，请明确列出该文档完整绝对路径，要求我补充；
- 不能凭空整体重写未提供原文的技术文档；
- 所有文件列表必须是完整绝对路径，每行一个文件。
```

---

## 11. 替换文档

AI 至少应输出以下上下文文档的完整内容：

```text
E:\AppProject\TDXLocalKit\docs\00-context\project-status.md
E:\AppProject\TDXLocalKit\docs\00-context\task-board.md
E:\AppProject\TDXLocalKit\docs\00-context\implementation-notes.md
E:\AppProject\TDXLocalKit\docs\00-context\ai-handoff.md
E:\AppProject\TDXLocalKit\docs\00-context\known-issues.md
E:\AppProject\TDXLocalKit\docs\00-context\next-action.md
E:\AppProject\TDXLocalKit\docs\00-context\session-log.md
```

AI 还必须根据影响分析输出相关技术文档完整内容。

你执行：

```text
1. 按文件路径整体替换；
2. 如果 AI 额外输出其他设计文档，也一并替换；
3. 不要手动改局部。
```

---

## 12. 保存 session summary

保存到：

```text
E:\AppProject\TDXLocalKit\docs\06-sessions\
```

命名规则：

```text
YYYY-MM-DD-phase-X.X-topic.md
```

示例：

```text
E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-02-phase-1.2-root-locator.md
```

---

## 13. 每轮结束检查

确认以下事项：

```text
1. 代码已替换；
2. 测试已通过；
3. 技术文档影响分析已输出；
4. 需要更新的技术文档已替换；
5. 上下文文档已替换；
6. session-log.md 已更新；
7. session summary 已保存；
8. next-action.md 已更新；
9. next-action.md 中有下一轮完整绝对路径文件列表；
10. 下一轮文件列表每行一个文件；
11. 下一轮文件列表没有通配符；
12. 下一轮文件列表没有目录路径；
13. 下一轮文件列表没有相对路径。
```

---

## 14. 下一轮开始

下一轮重新从第 1 步开始：

```text
打开 E:\AppProject\TDXLocalKit\docs\00-context\next-action.md
复制下一轮完整绝对路径文件列表
用合并软件合并
提交提示词 + 合并文本
```

---

## 15. AI 不守规则时的纠偏提示词

### 15.1 AI 没有给完整绝对路径

回复：

```text
请重新输出文件列表。必须每行一个完整绝对路径，不允许通配符、目录路径、相对路径或“相关文件”这类描述。
```

---

### 15.2 AI 只给代码片段

回复：

```text
请按规则输出完整文件内容，不能只给片段。每个文件必须包含完整绝对路径和完整可替换内容。
```

---

### 15.3 AI 凭空猜测文件内容

回复：

```text
你没有看到该文件的实际内容，不能凭推测修改。请列出需要我补充的完整绝对路径文件列表。
```

---

### 15.4 AI 想用通配符

回复：

```text
不能使用通配符。请逐个列出完整绝对路径，每行一个文件。
```

---

### 15.5 AI 要求我自行判断

回复：

```text
我不会自行判断文件范围。请你根据当前任务明确列出需要我提供的完整绝对路径文件列表，每行一个文件。
```

---

### 15.6 AI 只更新上下文文档，不检查技术文档

回复：

```text
请补充技术文档影响分析。不能只更新 docs\00-context。你必须列出本轮代码影响哪些技术文档、哪些需要更新、哪些已检查但无需更新及原因，并判断是否需要新增或更新 ADR。
```

---

### 15.7 AI 要整体重写未提供原文的技术文档

回复：

```text
你没有看到该技术文档的原文，不能凭空整体重写。请列出需要我补充的完整绝对路径文件列表，或者仅输出明确标注的“建议追加内容”。
```

---

## 16. 用户永远只需要记住一句话

```text
打开 next-action.md → 复制文件列表 → 合并 → 发送提示词和合并文本 → 替换 AI 输出 → 跑测试 → 反馈结果 → 更新技术文档和上下文文档 → 保存 session summary。
```
