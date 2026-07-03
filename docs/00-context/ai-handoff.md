# AI Handoff：TDXLocalKit 开发交接记录

> 本文件用于 AI 对话上下文丢失后的无缝接续。  
> 每轮 AI 协助开发结束前必须更新。  
> 后续如果更换 AI 或开启新对话，应首先提供本文件内容。

---

## 1. 项目一句话说明

TDXLocalKit 是一个 Python SDK，用于解析和访问通达信本地缓存文件，包括证券档案、日线、分钟线、板块、基本面、交易日历、除权除息和复权行情等。

项目采用领域分层架构：

```text
core / io / formats / domain / client / export / storage
```

---

## 2. 当前项目阶段

当前处于：

```text
Phase 1.4：TNF parser
```

Phase 1.1 核心类型与错误体系初版已经完成。

Phase 1.2 TDX 根目录识别已经完成。

Phase 1.3 Reader 与格式工具已经完成。

下一步需要实现：

```text
tdxlocalkit/domain/security/__init__.py
tdxlocalkit/domain/security/models.py
tdxlocalkit/domain/security/enums.py
tdxlocalkit/domain/security/spec.py
tdxlocalkit/domain/security/tnf.py
tdxlocalkit/domain/security/classifier.py
tests/unit/domain/security/__init__.py
tests/unit/domain/security/test_models.py
tests/unit/domain/security/test_spec.py
tests/unit/domain/security/test_tnf.py
tests/unit/domain/security/test_classifier.py
```

---

## 3. 当前最重要约束

后续开发必须遵守：

1. Parser 默认返回 `ParseResult`；
2. Parser 不依赖 pandas；
3. pandas、polars、arrow 只能作为可选依赖；
4. 未知字段不得丢弃；
5. 新增文件必须有 FileSpec；
6. 新增 parser 必须有测试；
7. SecurityId 标准格式为 `sh.600519`；
8. 不得只用 6 位代码作为证券唯一标识；
9. TDX 根目录名称不固定；
10. 根目录通过 `T0002/hq_cache/` 和 `vipdoc/` 识别；
11. parser 层不得做根目录识别；
12. 根目录识别属于 `io/path_resolver.py`；
13. 重大架构变化必须新增 ADR；
14. FileSpec 路径必须相对 TDX 根目录；
15. 文档和测试必须随代码同步更新；
16. 自动路径修正必须使用 `TdxRootWarning`；
17. 多候选根目录必须抛 `TdxRootAmbiguousError`；
18. 找不到根目录必须抛 `TdxRootNotFoundError`；
19. 无效路径不得抛裸 `FileNotFoundError`；
20. `strict=True` 时不得自动修正路径。

---

## 4. 已接受的关键 ADR

| ADR | 决策 |
|---|---|
| ADR-0001 | 采用领域分层架构 |
| ADR-0002 | Parser 不依赖 pandas |
| ADR-0003 | SecurityId 使用 market + code |
| ADR-0004 | 使用 FileSpec 与破解状态管理文件格式 |
| ADR-0005 | 未知字段不得丢弃 |
| ADR-0006 | TDX 根目录自动识别与容错机制 |

---

## 5. 最近一次完成的事情

最近完成：

```text
1. 扩展 tdxlocalkit/io/filesystem.py；
2. 实现 ensure_file_exists()；
3. 实现 get_file_size()；
4. 实现 read_bytes()；
5. 创建 tdxlocalkit/io/binary_reader.py；
6. 实现 read_binary_file()；
7. 实现 read_bytes_range()；
8. 实现 iter_fixed_records()；
9. 创建 tdxlocalkit/io/encoding.py；
10. 实现 DecodedText；
11. 实现 decode_text_with_fallback()；
12. 默认编码顺序为 gbk / utf-8 / cp936 / latin1；
13. 创建 tdxlocalkit/io/text_reader.py；
14. 实现 read_text()；
15. 实现 read_text_with_fallback()；
16. 创建 tdxlocalkit/formats/__init__.py；
17. 创建 tdxlocalkit/formats/fixed_binary.py；
18. 实现 FixedRecordLayout；
19. 实现 validate_fixed_record_file()；
20. 实现 calculate_fixed_record_count()；
21. 实现 split_fixed_records()；
22. 创建 tdxlocalkit/formats/ini_like.py；
23. 实现 IniLikeLine；
24. 实现 iter_ini_like_lines()；
25. 实现 parse_ini_like_text()；
26. 创建 tdxlocalkit/formats/kline_binary.py；
27. 实现 KLINE_RECORD_SIZE / DAY_RECORD_SIZE / MINUTE_RECORD_SIZE；
28. 实现 validate_kline_file_size()；
29. 实现 calculate_kline_record_count()；
30. 新增 tests/unit/io/test_filesystem.py；
31. 新增 tests/unit/io/test_binary_reader.py；
32. 新增 tests/unit/io/test_encoding.py；
33. 新增 tests/unit/io/test_text_reader.py；
34. 新增 tests/unit/formats/test_fixed_binary.py；
35. 新增 tests/unit/formats/test_ini_like.py；
36. 新增 tests/unit/formats/test_kline_binary.py；
37. 将 tdxlocalkit/domain/common/test_market.py 迁移到 tests/unit/domain/common/test_market.py；
38. 将 tdxlocalkit/domain/common/test_security_id.py 迁移到 tests/unit/domain/common/test_security_id.py；
39. 删除源码目录中的误放测试文件；
40. 本地测试通过：pytest 112 passed；
41. 本地 lint 通过：ruff check . All checks passed；
42. 本地 format 检查通过：ruff format --check . 43 files already formatted。
```

---

## 6. 当前已完成代码范围

当前代码范围：

```text
tdxlocalkit/__init__.py
tdxlocalkit/py.typed
tdxlocalkit/core/__init__.py
tdxlocalkit/core/errors.py
tdxlocalkit/core/confidence.py
tdxlocalkit/core/filespec.py
tdxlocalkit/core/result.py
tdxlocalkit/core/parser.py
tdxlocalkit/core/registry.py
tdxlocalkit/domain/__init__.py
tdxlocalkit/domain/common/__init__.py
tdxlocalkit/domain/common/market.py
tdxlocalkit/domain/common/security_id.py
tdxlocalkit/io/__init__.py
tdxlocalkit/io/filesystem.py
tdxlocalkit/io/path_resolver.py
tdxlocalkit/io/binary_reader.py
tdxlocalkit/io/encoding.py
tdxlocalkit/io/text_reader.py
tdxlocalkit/formats/__init__.py
tdxlocalkit/formats/fixed_binary.py
tdxlocalkit/formats/ini_like.py
tdxlocalkit/formats/kline_binary.py
```

当前测试范围：

```text
tests/unit/core/test_errors.py
tests/unit/core/test_confidence.py
tests/unit/core/test_filespec.py
tests/unit/core/test_result.py
tests/unit/core/test_registry.py
tests/unit/domain/common/test_market.py
tests/unit/domain/common/test_security_id.py
tests/unit/io/test_path_resolver.py
tests/unit/io/test_filesystem.py
tests/unit/io/test_binary_reader.py
tests/unit/io/test_encoding.py
tests/unit/io/test_text_reader.py
tests/unit/formats/test_fixed_binary.py
tests/unit/formats/test_ini_like.py
tests/unit/formats/test_kline_binary.py
```

---

## 7. 当前正在做的事情

当前正在进入 Phase 1.4：

```text
TNF parser
```

需要实现：

```text
1. Security 领域模型；
2. SecurityType 初版；
3. TNF FileSpec；
4. TnfParser；
5. TNF 基础 classifier；
6. shs.tnf / szs.tnf / bjs.tnf 解析；
7. code/name 解析；
8. SecurityId 构造；
9. header/raw_bytes/unknown 保留；
10. ParseResult 返回；
11. 对应单元测试。
```

---

## 8. 下一步应做

下一步优先创建或修改：

```text
tdxlocalkit/domain/security/__init__.py
tdxlocalkit/domain/security/models.py
tdxlocalkit/domain/security/enums.py
tdxlocalkit/domain/security/spec.py
tdxlocalkit/domain/security/tnf.py
tdxlocalkit/domain/security/classifier.py
tests/unit/domain/security/__init__.py
tests/unit/domain/security/test_models.py
tests/unit/domain/security/test_spec.py
tests/unit/domain/security/test_tnf.py
tests/unit/domain/security/test_classifier.py
```

具体实现顺序建议：

```text
1. 实现 SecurityType 初版；
2. 实现 Security 模型，包含 security_id、code、name、market、raw、unknown、raw_bytes；
3. 实现 TNF FileSpec，路径相对 TDX 根目录；
4. 实现 TnfParser；
5. 复用 formats/fixed_binary.py 校验 50 字节 header 和 360 字节记录；
6. 复用 io/binary_reader.py 读取记录；
7. 复用 io/encoding.py 解码 name；
8. 根据文件名识别 Market；
9. 构造 SecurityId；
10. 保留未知字段；
11. 编写 synthetic fixture 单元测试；
12. 更新 TNF 文档和上下文文档。
```

---

## 9. Phase 1.2 期望行为

### 9.1 有效根目录

只要路径下同时存在：

```text
T0002/hq_cache/
vipdoc/
```

即可认为是有效 TDX 根目录。

根目录名称不参与判断。

---

### 9.2 自动向上修正

以下输入应能自动修正为根目录：

```text
{root}/vipdoc
{root}/vipdoc/sh
{root}/vipdoc/sh/lday
{root}/T0002
{root}/T0002/hq_cache
```

默认模式下：

```text
返回根目录，并发出 TdxRootWarning
```

---

### 9.3 自动向下搜索

如果传入父目录，且直接子目录中只有一个合法 TDX 根目录：

```text
返回该根目录，并发出 TdxRootWarning
```

如果有多个合法根目录：

```text
抛 TdxRootAmbiguousError
```

---

### 9.4 strict=True 行为

```python
TdxRootLocator(strict=True).locate(path)
```

或者等价参数行为下：

```text
只接受精确根目录；
不自动向上修正；
不自动向下搜索；
无效则抛 TdxRootNotFoundError。
```

---

### 9.5 auto_locate=False 行为

```text
不自动搜索；
只检查当前路径；
如果当前路径不是根目录，则抛 TdxRootNotFoundError。
```

---

## 10. 当前不要做的事情

当前阶段不要做：

```text
1. 不要实现 TdxLocal；
2. 不要实现 TNF parser；
3. 不要实现 DAY parser；
4. 不要实现 pandas 导出；
5. 不要实现 gbbq；
6. 不要实现复权；
7. 不要实现 SQLite / DuckDB；
8. 不要实现 CLI；
9. 不要实现插件系统；
10. 不要在 parser 层做根目录识别。
```

---

## 11. 后续开发优先阅读文件

如果 AI 上下文丢失，请先阅读：

```text
docs/00-context/project-status.md
docs/00-context/ai-handoff.md
docs/00-context/task-board.md
docs/00-context/dev-plan.md
docs/00-context/next-action.md
docs/00-context/session-log.md
docs/00-context/implementation-notes.md
docs/00-context/known-issues.md
docs/01-architecture/architecture.md
docs/01-architecture/strict-mode.md
docs/01-architecture/compatibility.md
docs/01-architecture/logging-design.md
docs/02-development/development-guideline.md
docs/05-testing/testing-strategy.md
docs/04-adr/0006-tdx-root-auto-locate.md
docs/06-sessions/2026-07-02-phase-1.1-core-types.md
```

---

## 12. 当前待确认问题

| 问题 | 状态 | 建议 |
|---|---|---|
| Phase 1.1 测试是否已在用户本地全部通过 | 待用户确认 | 请确认 `pytest`、`ruff check .`、`ruff format --check .` 输出 |
| `ParseResult.to_pandas()` 等导出方法引用的 export 模块尚未实现 | 已知问题 | Phase 3 前不要在测试中调用，或后续提供清晰 optional dependency 错误 |
| 根目录诊断报告格式 | 可初版实现为 dataclass | 先实现简单可断言结构 |
| auto_locate 与 strict 参数位置 | 待实现确认 | 建议 `TdxRootLocator.locate(path, auto_locate=True, strict=False)`，也可支持构造参数 |
| 是否需要单独 TdxRootDiagnosticReport dataclass | 可选 | 初版建议使用 dataclass，便于测试断言 |
| 中文路径测试是否受系统影响 | 需测试 | 使用 pytest `tmp_path / "通达信"` |
| next-action.md 是否已存在 | 待确认 | 如不存在，建议新增并指向 Phase 1.2 |

---

## 13. 下一轮 AI 指令建议

下一轮可直接对 AI 说：

```text
请先阅读我提供的项目上下文、架构文档、测试策略、TNF 文件格式文档、ADR 和当前代码。
当前 TDXLocalKit 已完成 Phase 1.3：Reader 与格式工具。
测试结果为 pytest 112 passed，ruff check . 通过，ruff format --check . 通过。

请继续 Phase 1.4：TNF parser。
优先实现 domain/security/models.py、domain/security/enums.py、domain/security/spec.py、domain/security/tnf.py、domain/security/classifier.py 和 tests/unit/domain/security/ 下的对应测试。

必须复用已实现的 io reader 与 formats/fixed_binary.py。
不要实现 DAY parser、needini parser、TdxLocal、Repository 或 pandas 导出。
必须遵守 parser 默认返回 ParseResult、parser 不依赖 pandas、未知字段不得丢弃、SecurityId 必须使用 market + code、FileSpec 路径必须相对 TDX 根目录、parser 层不得做根目录识别。
```

---

## 14. 每轮结束必须更新

每轮开发结束前，应更新：

```text
1. docs/project-status.md
2. docs/task-board.md
3. docs/ai-handoff.md
4. docs/implementation-notes.md
5. docs/known-issues.md
```

如发生 API 或架构变化，还应更新：

```text
docs/api-design.md
docs/architecture.md
docs/adr/
```
