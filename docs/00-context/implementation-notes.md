# TDXLocalKit 实现笔记

> 本文件用于记录开发过程中较小但重要的实现决策、实现细节、临时约束和后续注意事项。  
> 重大架构决策应写入 `docs/adr/`，不应只写在本文档中。

---

## 1. 文档用途

本文档记录：

1. 代码实现过程中的具体选择；
2. 尚不足以成为 ADR 的实现说明；
3. parser 字段偏移验证过程；
4. 测试样本构造说明；
5. bug 修复原因；
6. 临时兼容策略；
7. 后续需要回头验证的实现细节。

---

## 2. 记录规则

1. 只追加，不删除历史；
2. 每条记录必须包含日期；
3. 必须说明相关文件；
4. 如果实现偏离文档，应同步更新对应设计文档；
5. 如果事项影响架构、API 或兼容性，应新增 ADR；
6. 临时方案必须标记为 `Temporary`。

---

## 3. 记录模板

```markdown
## YYYY-MM-DD：主题

### 背景

说明为什么记录。

### 实现说明

说明代码如何实现。

### 相关文件

```text
tdxlocalkit/...
tests/...
docs/...
```

### 后续事项

- ...
```

---

## 4. 2026-07-02：建立长期开发文档跟踪机制

### 背景

TDXLocalKit 是长期项目，一次 AI 对话上下文不足以承载完整开发历史。为了防止后续对话上下文丢失，需要建立可持续的文档跟踪机制。

### 实现说明

新增以下文档：

```text
docs/project-status.md
docs/dev-plan.md
docs/task-board.md
docs/ai-handoff.md
docs/implementation-notes.md
docs/known-issues.md
```

并补充专题文档：

```text
docs/repository-design.md
docs/export-design.md
docs/logging-design.md
docs/strict-mode.md
docs/schema-policy.md
docs/fixture-policy.md
docs/compatibility.md
docs/release-process.md
docs/performance-baseline.md
docs/api-stability-policy.md
docs/ci.md
```

### 相关文件

```text
docs/project-status.md
docs/dev-plan.md
docs/task-board.md
docs/ai-handoff.md
docs/implementation-notes.md
docs/known-issues.md
```

### 后续事项

- 每轮开发结束前更新状态文档；
- Phase 1.1 开始前初始化 Python 工程；
- 如选择构建工具、类型检查工具，必要时新增 ADR。

---

## 5. 2026-07-02：SecurityId 实现约束预记录

### 背景

SecurityId 是跨文件关联的核心键，已由 ADR-0003 决定采用 `market + code`，标准字符串为 `sh.600519`。

### 实现说明

后续实现 `SecurityId.from_string()` 时应支持：

```text
sh.600519
sh600519
SH600519
600519.sh
600519.SH
```

不支持：

```text
600519
xx.600519
sh.abc123
sh.60051
sh.6005199
```

原因是单独 6 位代码不能唯一确定市场，不应静默推断。

### 相关文件

```text
docs/adr/0003-security-id-is-market-plus-code.md
docs/data-models.md
docs/api-design.md
tdxlocalkit/domain/common/security_id.py
tests/unit/domain/common/test_security_id.py
```

### 后续事项

- Phase 1.1 实现 SecurityId；
- 编写全部输入兼容性测试；
- 错误应使用 `TdxValidationError` 或专用子类。

---

## 6. 2026-07-02：根目录识别实现约束预记录

### 背景

TDX 根目录名称由用户自定义，不固定。

### 实现说明

后续实现 `TdxRootLocator` 时只能使用以下强特征判断根目录：

```text
T0002/hq_cache/
vipdoc/
```

不得使用目录名判断，例如不得假设目录名是：

```text
tdx
new_tdx
通达信
```

### 相关文件

```text
docs/adr/0006-tdx-root-auto-locate.md
docs/architecture.md
tdxlocalkit/io/path_resolver.py
tests/unit/io/test_path_resolver.py
```

### 后续事项

- Phase 1.2 实现；
- 构造不同名称的 fixture 目录；
- 测试中文路径、随机目录名、父目录、多候选。

---

## 7. 2026-07-02：parser 实现顺序预记录

### 背景

不应一开始实现所有 parser，应按照依赖顺序逐步推进。

### 实现说明

第一批 parser 顺序为：

```text
1. TNF 证券档案
2. DAY 日线
3. needini 交易日历
```

原因：

1. TNF 是证券基础信息；
2. DAY 是行情核心；
3. needini 是日期服务基础；
4. 这三者构成最小可用 SDK。

### 后续事项

- TNF 初版仅解析已确认字段；
- DAY 初版必须保留 unknown_8；
- needini 初版不处理特殊调休交易日。

---

## 8. 2026-07-02：完成 Phase 1.1 核心类型初版

### 背景

Phase 1.1 的目标是为后续 TDX 根目录识别、parser、repository、client 和导出层建立最小核心抽象。

本阶段在 Phase 0.5 文档体系建立之后执行，主要完成 Python 工程初始化与核心类型实现。

### 实现说明

本次完成以下工程与核心代码：

```text
pyproject.toml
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
```

同时设计并创建核心类型单元测试：

```text
tests/unit/core/test_errors.py
tests/unit/core/test_confidence.py
tests/unit/core/test_filespec.py
tests/unit/core/test_result.py
tests/unit/core/test_registry.py
tests/unit/domain/common/test_market.py
tests/unit/domain/common/test_security_id.py
```

### 关键实现点

1. `pyproject.toml` 使用 `hatchling` 作为构建后端。
2. 当前项目版本为 `0.1.0.dev0`。
3. Python 最低版本为 `>=3.10`。
4. 核心依赖为空。
5. pandas、polars、pyarrow、dbfread 作为 optional dependencies。
6. dev 依赖包含 pytest、pytest-cov、ruff、mypy、build。
7. `tdxlocalkit/py.typed` 已创建，包声明为 typed package。
8. `core/errors.py` 已包含根目录识别需要的错误和 warning 类型。
9. `core/confidence.py` 定义了 `CrackStatus`、`FieldConfidence`、`FileFormat`、`ApiStability`。
10. `FileSpec.relative_paths` 会校验路径必须相对 TDX 根目录，不允许绝对路径或盘符路径。
11. `ParseResult` 默认不依赖 pandas，只在调用 `to_pandas()`、`to_polars()`、`to_arrow()` 时延迟导入导出模块。
12. `Parser` 抽象明确只解析具体文件路径，不负责根目录定位。
13. `FileSpecRegistry` 提供轻量 FileSpec 注册与查询能力。
14. `Market` 支持 `from_id()`、`from_prefix()`、`from_tnf_file()`。
15. `SecurityId` 标准字符串为 `sh.600519`。
16. `SecurityId.from_string()` 支持 `sh.600519`、`sh600519`、`SH600519`、`600519.sh`、`600519.SH`。
17. `SecurityId` 明确拒绝单独 6 位代码，因为无法推断市场。

### 测试说明

当前任务看板中 Phase 1.1 测试任务已标记为 `Done`，验收标准写为 `pytest 通过`。

但当前上下文未提供实际本地命令输出，例如：

```text
pytest
ruff check .
ruff format --check .
```

因此仍建议用户确认本地实际运行结果。

### 相关文件

```text
E:\AppProject\TDXLocalKit\pyproject.toml
E:\AppProject\TDXLocalKit\tdxlocalkit\core\errors.py
E:\AppProject\TDXLocalKit\tdxlocalkit\core\confidence.py
E:\AppProject\TDXLocalKit\tdxlocalkit\core\filespec.py
E:\AppProject\TDXLocalKit\tdxlocalkit\core\result.py
E:\AppProject\TDXLocalKit\tdxlocalkit\core\parser.py
E:\AppProject\TDXLocalKit\tdxlocalkit\core\registry.py
E:\AppProject\TDXLocalKit\tdxlocalkit\domain\common\market.py
E:\AppProject\TDXLocalKit\tdxlocalkit\domain\common\security_id.py
```

### 后续事项

下一步进入 Phase 1.2，实现：

```text
E:\AppProject\TDXLocalKit\tdxlocalkit\io\__init__.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\filesystem.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\path_resolver.py
E:\AppProject\TDXLocalKit\tests\unit\io\__init__.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_path_resolver.py
```

重点验证：

1. 路径规范化；
2. 当前路径强特征识别；
3. 向上搜索；
4. 向下搜索；
5. 自动修正 warning；
6. 多候选报错；
7. strict 模式；
8. auto_locate=False；
9. 根目录名称不固定；
10. 中文路径。

---

## 9. 2026-07-03：完成 Phase 1.2 TDX 根目录识别

### 背景

Phase 1.2 的目标是实现 TDX 本地数据根目录自动识别、路径规范化、路径诊断、自动修正 warning、多候选报错和严格模式行为。

该能力是后续 `TdxLocal(root)`、Repository 和各类 parser 访问本地文件的入口基础。

### 实现说明

本阶段新增 IO 模块：

```text
tdxlocalkit/io/__init__.py
tdxlocalkit/io/filesystem.py
tdxlocalkit/io/path_resolver.py
```

新增测试模块：

```text
tests/unit/io/__init__.py
tests/unit/io/test_path_resolver.py
```

同时补齐测试包标记文件，避免 `tests/unit/io` 与 Python 标准库 `io` 发生 pytest 收集冲突：

```text
tests/__init__.py
tests/unit/__init__.py
```

核心实现对象：

```python
normalize_path
TdxRootCandidate
TdxRootDiagnosticReport
TdxRootDiagnostic
TdxRootLocator
```

核心行为：

1. `normalize_path()` 支持字符串、`Path`、首尾空格清理、`~` 展开、相对路径解析；
2. `TdxRootLocator.is_valid_root()` 通过强特征判断根目录；
3. 强特征为同时存在 `T0002/hq_cache/` 和 `vipdoc/`；
4. 当前路径是根目录时直接返回；
5. 默认模式下支持向上搜索最多 4 级；
6. 默认模式下支持向下搜索直接子目录 1 层；
7. 唯一候选自动修正并发出 `TdxRootWarning`；
8. 多候选抛出 `TdxRootAmbiguousError`；
9. 找不到抛出 `TdxRootNotFoundError`；
10. `strict=True` 不自动修正；
11. `auto_locate=False` 不自动搜索；
12. 根目录名称不参与判断；
13. 中文路径已通过测试。

### 测试说明

本轮本地测试结果：

```text
pytest：45 passed
ruff check .：All checks passed
ruff format --check .：26 files already formatted
```

其中根目录识别测试覆盖：

1. 路径规范化；
2. 正确根目录识别；
3. 子目录向上修正；
4. 父目录向下搜索；
5. 多候选报错；
6. 无效路径报错；
7. 不存在路径报项目自定义错误；
8. strict 模式；
9. auto_locate=False；
10. 根目录名称不固定；
11. 中文路径；
12. 诊断报告；
13. 最大向上搜索深度。

### 相关文件

```text
E:\AppProject\TDXLocalKit\tdxlocalkit\io\__init__.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\filesystem.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\path_resolver.py
E:\AppProject\TDXLocalKit\tests\__init__.py
E:\AppProject\TDXLocalKit\tests\unit\__init__.py
E:\AppProject\TDXLocalKit\tests\unit\io\__init__.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_path_resolver.py
```

### 后续事项

下一步进入 Phase 1.3：Reader 与格式工具。

优先实现：

```text
tdxlocalkit/io/binary_reader.py
tdxlocalkit/io/text_reader.py
tdxlocalkit/io/encoding.py
tdxlocalkit/formats/fixed_binary.py
tdxlocalkit/formats/ini_like.py
tdxlocalkit/formats/kline_binary.py
```

注意：

1. Phase 1.3 可继续复用 `normalize_path()`；
2. 文件不存在应使用 `TdxFileNotFoundError`，不得抛裸 `FileNotFoundError`；
3. parser 层仍不得做根目录识别；
4. 不要提前实现 TNF、DAY 或 TdxLocal。

---

## 10. 2026-07-03：完成 Phase 1.3 Reader 与格式工具

### 背景

Phase 1.3 的目标是为后续 TNF、DAY、minute、needini 等 parser 提供底层文件读取能力和通用格式校验能力。

本阶段不实现具体 parser，不构造领域模型，不引入 pandas、polars 或 pyarrow。

### 实现说明

本轮完成 IO reader 与 formats 工具初版。

新增或扩展 IO 文件：

```text
tdxlocalkit/io/filesystem.py
tdxlocalkit/io/binary_reader.py
tdxlocalkit/io/encoding.py
tdxlocalkit/io/text_reader.py
tdxlocalkit/io/__init__.py
```

新增 formats 文件：

```text
tdxlocalkit/formats/__init__.py
tdxlocalkit/formats/fixed_binary.py
tdxlocalkit/formats/ini_like.py
tdxlocalkit/formats/kline_binary.py
```

核心能力：

1. `ensure_file_exists()`；
2. `get_file_size()`；
3. `read_bytes()`；
4. `read_binary_file()`；
5. `read_bytes_range()`；
6. `iter_fixed_records()`；
7. `DecodedText`；
8. `decode_text_with_fallback()`；
9. `read_text()`；
10. `read_text_with_fallback()`；
11. `FixedRecordLayout`；
12. `validate_fixed_record_file()`；
13. `calculate_fixed_record_count()`；
14. `split_fixed_records()`；
15. `IniLikeLine`；
16. `iter_ini_like_lines()`；
17. `parse_ini_like_text()`；
18. `validate_kline_file_size()`；
19. `calculate_kline_record_count()`。

错误策略：

1. 文件不存在使用 `TdxFileNotFoundError`；
2. 文件格式或读取失败使用 `TdxFileFormatError`；
3. 编码失败使用 `TdxDecodeError`；
4. 参数非法使用 `TdxValidationError`；
5. 不向项目 API 泄露裸 `FileNotFoundError`。

编码 fallback 策略：

1. 默认编码顺序为 `gbk`、`utf-8`、`cp936`、`latin1`；
2. 底层 IO 返回 `DecodedText.used_fallback`；
3. 后续 parser 可将 fallback 转换为 `ParseWarning(code="ENCODING_FALLBACK")`。

本轮还完成测试职责修正，将误放在源码目录下的测试文件：

```text
tdxlocalkit/domain/common/test_market.py
tdxlocalkit/domain/common/test_security_id.py
```

迁移到：

```text
tests/unit/domain/common/test_market.py
tests/unit/domain/common/test_security_id.py
```

### 测试说明

本轮本地验证结果：

```text
pytest：112 passed
ruff check .：All checks passed
ruff format --check .：43 files already formatted
```

### 相关文件

```text
E:\AppProject\TDXLocalKit\tdxlocalkit\io\filesystem.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\binary_reader.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\encoding.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\text_reader.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\__init__.py
E:\AppProject\TDXLocalKit\tdxlocalkit\formats\__init__.py
E:\AppProject\TDXLocalKit\tdxlocalkit\formats\fixed_binary.py
E:\AppProject\TDXLocalKit\tdxlocalkit\formats\ini_like.py
E:\AppProject\TDXLocalKit\tdxlocalkit\formats\kline_binary.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_filesystem.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_binary_reader.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_encoding.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_text_reader.py
E:\AppProject\TDXLocalKit\tests\unit\formats\test_fixed_binary.py
E:\AppProject\TDXLocalKit\tests\unit\formats\test_ini_like.py
E:\AppProject\TDXLocalKit\tests\unit\formats\test_kline_binary.py
E:\AppProject\TDXLocalKit\tests\unit\domain\common\test_market.py
E:\AppProject\TDXLocalKit\tests\unit\domain\common\test_security_id.py
```

### 后续事项

下一步进入 Phase 1.4：TNF parser。

优先实现：

```text
tdxlocalkit/domain/security/models.py
tdxlocalkit/domain/security/enums.py
tdxlocalkit/domain/security/spec.py
tdxlocalkit/domain/security/tnf.py
tdxlocalkit/domain/security/classifier.py
tests/unit/domain/security/
```

注意：

1. TNF parser 必须复用 Phase 1.3 的 reader 与 fixed_binary 工具；
2. TNF parser 默认返回 `ParseResult`；
3. 不得依赖 pandas；
4. 未知字段不得丢弃；
5. 必须使用 `SecurityId`；
6. 必须新增 FileSpec；
7. 必须更新 TNF 文件格式文档。
