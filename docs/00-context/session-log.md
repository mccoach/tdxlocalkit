# TDXLocalKit Session Log

> 本文件用于记录每轮 AI 协助开发会话的索引。  
> 详细内容保存在 `docs/06-sessions/` 下。  
> 每轮开发结束前必须更新。

---

## 1. 使用说明

本文件是 TDXLocalKit 历史开发会话和后续开发会话的索引。

用途：

1. 快速查看项目已经经历过哪些开发会话；
2. 关联每轮会话的详细 session 文件；
3. 帮助 AI 或开发者在上下文丢失后恢复历史脉络；
4. 记录每轮会话所属 Phase、主题、类型和状态；
5. 与 `project-status.md`、`task-board.md`、`ai-handoff.md` 共同构成连续开发上下文。

详细记录文件应放在：

```text
E:\AppProject\TDXLocalKit\docs\06-sessions\
```

命名建议：

```text
YYYY-MM-DD-phase-x.x-topic.md
```

---

## 2. 会话索引

| 日期 | Phase | 主题 | 类型 | 状态 | Session 文件 |
|---|---|---|---|---|---|
| 2026-07-02 | Phase 0.5 | 文档体系与开发机制建立 | 历史追溯 | 已完成 | `docs/06-sessions/2026-07-02-phase-0.5-doc-system.md` |
| 2026-07-02 | Phase 1.1 | 工程初始化与核心类型初版 | 历史追溯 | 已完成 | `docs/06-sessions/2026-07-02-phase-1.1-core-types.md` |
| 2026-07-03 | Phase 1.2 | TDX 根目录识别 | 实际开发 | 已完成 | `docs/06-sessions/2026-07-03-phase-1.2-root-locator.md` |
| 2026-07-03 | Phase 1.3 | Reader 与格式工具 | 实际开发 | 已完成 | `docs/06-sessions/2026-07-03-phase-1.3-reader-format-tools.md` |

---

## 3. 最近会话摘要

最近一次已完成的实际开发会话是：

```text
2026-07-03 Phase 1.3：Reader 与格式工具
```

该会话完成了：

- 扩展 `tdxlocalkit/io/filesystem.py`；
- 实现 `ensure_file_exists()`；
- 实现 `get_file_size()`；
- 实现 `read_bytes()`；
- 创建 `tdxlocalkit/io/binary_reader.py`；
- 实现 `read_binary_file()`；
- 实现 `read_bytes_range()`；
- 实现 `iter_fixed_records()`；
- 创建 `tdxlocalkit/io/encoding.py`；
- 实现 `DecodedText`；
- 实现 `decode_text_with_fallback()`；
- 创建 `tdxlocalkit/io/text_reader.py`；
- 实现 `read_text()`；
- 实现 `read_text_with_fallback()`；
- 创建 `tdxlocalkit/formats/__init__.py`；
- 创建 `tdxlocalkit/formats/fixed_binary.py`；
- 实现 `FixedRecordLayout`；
- 实现 `validate_fixed_record_file()`；
- 实现 `calculate_fixed_record_count()`；
- 实现 `split_fixed_records()`；
- 创建 `tdxlocalkit/formats/ini_like.py`；
- 实现 `IniLikeLine`；
- 实现 `iter_ini_like_lines()`；
- 实现 `parse_ini_like_text()`；
- 创建 `tdxlocalkit/formats/kline_binary.py`；
- 实现 `KLINE_RECORD_SIZE`、`DAY_RECORD_SIZE`、`MINUTE_RECORD_SIZE`；
- 实现 `validate_kline_file_size()`；
- 实现 `calculate_kline_record_count()`；
- 新增 `tests/unit/io/test_filesystem.py`；
- 新增 `tests/unit/io/test_binary_reader.py`；
- 新增 `tests/unit/io/test_encoding.py`；
- 新增 `tests/unit/io/test_text_reader.py`；
- 新增 `tests/unit/formats/test_fixed_binary.py`；
- 新增 `tests/unit/formats/test_ini_like.py`；
- 新增 `tests/unit/formats/test_kline_binary.py`；
- 将 `tdxlocalkit/domain/common/test_market.py` 迁移到 `tests/unit/domain/common/test_market.py`；
- 将 `tdxlocalkit/domain/common/test_security_id.py` 迁移到 `tests/unit/domain/common/test_security_id.py`；
- 删除源码目录中误放的测试文件；
- 完成本地测试验证。

本轮验证结果：

```text
ruff check . --fix：All checks passed
ruff format .：43 files left unchanged
ruff check .：All checks passed
ruff format --check .：43 files already formatted
pytest：112 passed in 0.77s
```

根据当前项目状态，项目已进入：

```text
Phase 1.4：TNF parser
```

---

## 4. 下一步

下一步唯一动作：

```text
继续 Phase 1.4：实现 TNF parser。
```

应优先实现：

```text
E:\AppProject\TDXLocalKit\tdxlocalkit\domain\security\__init__.py
E:\AppProject\TDXLocalKit\tdxlocalkit\domain\security\models.py
E:\AppProject\TDXLocalKit\tdxlocalkit\domain\security\enums.py
E:\AppProject\TDXLocalKit\tdxlocalkit\domain\security\spec.py
E:\AppProject\TDXLocalKit\tdxlocalkit\domain\security\tnf.py
E:\AppProject\TDXLocalKit\tdxlocalkit\domain\security\classifier.py
E:\AppProject\TDXLocalKit\tests\unit\domain\security\__init__.py
E:\AppProject\TDXLocalKit\tests\unit\domain\security\test_models.py
E:\AppProject\TDXLocalKit\tests\unit\domain\security\test_spec.py
E:\AppProject\TDXLocalKit\tests\unit\domain\security\test_tnf.py
E:\AppProject\TDXLocalKit\tests\unit\domain\security\test_classifier.py
```

实现必须遵守：

```text
E:\AppProject\TDXLocalKit\docs\01-architecture\architecture.md
E:\AppProject\TDXLocalKit\docs\01-architecture\data-models.md
E:\AppProject\TDXLocalKit\docs\01-architecture\schema-policy.md
E:\AppProject\TDXLocalKit\docs\01-architecture\api-design.md
E:\AppProject\TDXLocalKit\docs\02-development\development-guideline.md
E:\AppProject\TDXLocalKit\docs\02-development\extension-guide.md
E:\AppProject\TDXLocalKit\docs\05-testing\testing-strategy.md
E:\AppProject\TDXLocalKit\docs\03-file-formats\tnf.md
E:\AppProject\TDXLocalKit\docs\04-adr\0001-use-domain-layered-architecture.md
E:\AppProject\TDXLocalKit\docs\04-adr\0002-parser-does-not-depend-on-pandas.md
E:\AppProject\TDXLocalKit\docs\04-adr\0003-security-id-is-market-plus-code.md
E:\AppProject\TDXLocalKit\docs\04-adr\0004-use-filespec-and-crack-status.md
E:\AppProject\TDXLocalKit\docs\04-adr\0005-preserve-unknown-fields.md
```

---

## 5. 维护规则

- 每轮开发结束必须追加一条记录。
- 每轮开发结束必须创建对应的 `docs/06-sessions/*.md` 文件。
- session 文件不得覆盖历史事实。
- 历史追溯记录必须标注为“历史追溯”。
- 实际开发会话应标注为“实际开发”。
- 测试结果不明确时必须标注“需用户确认”。
- 不得凭空补写未发生的代码实现、测试结果或架构决策。
- 如果某轮会话修改了任务状态，必须同步检查 `task-board.md`。
- 如果某轮会话改变了当前阶段，必须同步检查 `project-status.md`。
- 如果某轮会话形成了新约束，必须同步检查 `ai-handoff.md` 和 `implementation-notes.md`。
- 如果某轮会话产生重大架构决策，必须新增或更新 ADR。

---

## 6. 下一轮计划记录

下一轮完成 Phase 1.4 后，应新增：

```text
E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-03-phase-1.4-tnf-parser.md
```

并在本文件 `## 2. 会话索引` 中追加一行，例如：

```markdown
| 2026-07-03 | Phase 1.4 | TNF parser | 实际开发 | 已完成 | `docs/06-sessions/2026-07-03-phase-1.4-tnf-parser.md` |
```

如果 Phase 1.4 未在同一天完成，应按实际日期命名 session 文件。
