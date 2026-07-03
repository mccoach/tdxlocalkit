# TDXLocalKit Next Action

> 本文件只记录下一步唯一动作。  
> 如果 AI 上下文丢失，应在阅读 `project-status.md`、`ai-handoff.md`、`task-board.md` 后查看本文件。

---

## 1. 当前唯一下一步

```text
继续 Phase 1.3：Reader 与格式工具。
```

---

## 2. 当前状态

Phase 1.2：TDX 根目录识别已完成。

已完成：

```text
1. tdxlocalkit/io/__init__.py；
2. tdxlocalkit/io/filesystem.py；
3. tdxlocalkit/io/path_resolver.py；
4. tests/unit/io/test_path_resolver.py；
5. normalize_path()；
6. TdxRootCandidate；
7. TdxRootDiagnosticReport；
8. TdxRootDiagnostic；
9. TdxRootLocator；
10. 当前路径强特征识别；
11. 向上搜索最多 4 级；
12. 向下搜索直接子目录 1 层；
13. 自动修正 TdxRootWarning；
14. 多候选 TdxRootAmbiguousError；
15. 找不到 TdxRootNotFoundError；
16. strict=True 不自动修正；
17. auto_locate=False 不自动搜索；
18. 根目录名称不固定；
19. 中文路径测试；
20. pytest 收集 io 目录与标准库 io 冲突修复。
```

本轮验证结果：

```text
pytest：45 passed
ruff check .：All checks passed
ruff format --check .：26 files already formatted
```

---

## 3. 下一轮目标

实现 parser 所需的底层 Reader 与格式工具。

---

## 4. 建议新增或修改文件

```text
E:\AppProject\TDXLocalKit\tdxlocalkit\io\filesystem.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\binary_reader.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\text_reader.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\encoding.py
E:\AppProject\TDXLocalKit\tdxlocalkit\formats\__init__.py
E:\AppProject\TDXLocalKit\tdxlocalkit\formats\fixed_binary.py
E:\AppProject\TDXLocalKit\tdxlocalkit\formats\ini_like.py
E:\AppProject\TDXLocalKit\tdxlocalkit\formats\kline_binary.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_binary_reader.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_text_reader.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_encoding.py
E:\AppProject\TDXLocalKit\tests\unit\formats\__init__.py
E:\AppProject\TDXLocalKit\tests\unit\formats\test_fixed_binary.py
E:\AppProject\TDXLocalKit\tests\unit\formats\test_ini_like.py
E:\AppProject\TDXLocalKit\tests\unit\formats\test_kline_binary.py
```

---

## 5. 必须实现能力

```text
1. 文件存在性检查；
2. 文件大小读取；
3. 读取 bytes；
4. 固定长度记录迭代；
5. 文件大小对齐校验；
6. 文本读取；
7. 编码 fallback；
8. 编码 fallback warning；
9. INI 风格文本基础解析；
10. K 线二进制通用结构辅助。
```

---

## 6. 必须遵守文档

```text
E:\AppProject\TDXLocalKit\docs\01-architecture\architecture.md
E:\AppProject\TDXLocalKit\docs\01-architecture\logging-design.md
E:\AppProject\TDXLocalKit\docs\01-architecture\compatibility.md
E:\AppProject\TDXLocalKit\docs\02-development\development-guideline.md
E:\AppProject\TDXLocalKit\docs\05-testing\testing-strategy.md
```

---

## 7. 本轮不要做

```text
1. 不要实现 TdxLocal；
2. 不要实现 TNF parser；
3. 不要实现 DAY parser；
4. 不要实现 pandas 导出；
5. 不要实现 Repository；
6. 不要实现 gbbq；
7. 不要实现复权；
8. 不要实现 SQLite / DuckDB；
9. 不要实现 CLI；
10. 不要在 parser 层做根目录识别。
```

---

## 8. 完成后必须更新

```text
E:\AppProject\TDXLocalKit\docs\00-context\project-status.md
E:\AppProject\TDXLocalKit\docs\00-context\task-board.md
E:\AppProject\TDXLocalKit\docs\00-context\ai-handoff.md
E:\AppProject\TDXLocalKit\docs\00-context\implementation-notes.md
E:\AppProject\TDXLocalKit\docs\00-context\known-issues.md
E:\AppProject\TDXLocalKit\docs\00-context\session-log.md
E:\AppProject\TDXLocalKit\docs\00-context\next-action.md
E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-03-phase-1.3-reader-format-tools.md
```
