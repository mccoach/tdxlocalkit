# TDXLocalKit Next Action

> 本文件只记录下一步唯一动作。  
> 如果 AI 上下文丢失，应在阅读 `project-status.md`、`ai-handoff.md`、`task-board.md` 后查看本文件。

---

## 1. 当前唯一下一步

```text
继续 Phase 1.4：TNF parser。
```

---

## 2. 当前状态

Phase 1.3：Reader 与格式工具已完成。

已完成：

```text
1. tdxlocalkit/io/filesystem.py 文件存在性、大小、bytes 读取辅助；
2. tdxlocalkit/io/binary_reader.py；
3. tdxlocalkit/io/encoding.py；
4. tdxlocalkit/io/text_reader.py；
5. tdxlocalkit/formats/__init__.py；
6. tdxlocalkit/formats/fixed_binary.py；
7. tdxlocalkit/formats/ini_like.py；
8. tdxlocalkit/formats/kline_binary.py；
9. tests/unit/io/test_filesystem.py；
10. tests/unit/io/test_binary_reader.py；
11. tests/unit/io/test_encoding.py；
12. tests/unit/io/test_text_reader.py；
13. tests/unit/formats/test_fixed_binary.py；
14. tests/unit/formats/test_ini_like.py；
15. tests/unit/formats/test_kline_binary.py；
16. domain/common 测试迁移到 tests/unit/domain/common/。
```

本轮验证结果：

```text
pytest：112 passed
ruff check .：All checks passed
ruff format --check .：43 files already formatted
```

---

## 3. 下一轮目标

实现第一批业务 parser：TNF 证券基础档案 parser。

---

## 4. 建议新增或修改文件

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

---

## 5. 必须实现能力

```text
1. Security 领域模型；
2. SecurityType 初版枚举；
3. TNF FileSpec；
4. 解析 shs.tnf / szs.tnf / bjs.tnf；
5. 文件头 50 字节；
6. 记录长度 360 字节；
7. 文件大小校验 `(file_size - 50) % 360 == 0`；
8. 根据文件名识别 Market；
9. 解析 code；
10. 解析 name；
11. 构造 SecurityId；
12. 保留 header、raw_bytes、unknown；
13. 返回 ParseResult；
14. 文件不存在抛 TdxFileNotFoundError；
15. 文件结构错误抛 TdxFileFormatError；
16. 编码 fallback 后生成 ParseWarning。
```

---

## 6. 必须遵守文档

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

## 7. 本轮不要做

```text
1. 不要实现 TdxLocal；
2. 不要实现 DAY parser；
3. 不要实现 needini parser；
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
E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-03-phase-1.4-tnf-parser.md
```
