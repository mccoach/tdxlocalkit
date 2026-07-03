# TDXLocalKit 项目状态总览

> 本文件是 TDXLocalKit 长期连续开发的入口文档。  
> 每次开发会话结束前必须更新。  
> 如果后续 AI 对话上下文丢失，下一轮应优先阅读本文件。

---

## 1. 文档信息

| 项目 | 内容 |
|---|---|
| 文档名称 | 项目状态总览 |
| 项目名称 | TDXLocalKit |
| 当前版本 | v0.1.0-dev |
| 当前阶段 | Phase 1.3：Reader 与格式工具 |
| 当前状态 | Phase 1.2 TDX 根目录识别已完成，准备进入 Reader 与格式工具 |
| 最近更新时间 | 2026-07-03 |
| 维护方式 | 每轮开发结束前更新 |

---

## 2. 项目一句话说明

TDXLocalKit 是一个用于解析和访问通达信本地缓存文件的 Python SDK，采用领域分层架构，默认返回内部数据模型和 `ParseResult`，不强制依赖 pandas，并通过 `SecurityId(market, code)` 进行跨文件关联。

---

## 3. 当前阶段说明

当前处于：

```text
Phase 1.3：Reader 与格式工具
```

上一阶段 Phase 1.2 已完成 TDX 本地数据根目录自动识别、路径规范化、路径诊断、自动修正 warning、多候选报错和严格模式行为。

Phase 1.2 已完成核心文件：

```text
E:\AppProject\TDXLocalKit\tdxlocalkit\io\__init__.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\filesystem.py
E:\AppProject\TDXLocalKit\tdxlocalkit\io\path_resolver.py
E:\AppProject\TDXLocalKit\tests\unit\io\__init__.py
E:\AppProject\TDXLocalKit\tests\unit\io\test_path_resolver.py
```

Phase 1.2 还补齐了测试包标记文件，避免 `tests/unit/io` 与 Python 标准库 `io` 在 pytest 收集时冲突：

```text
E:\AppProject\TDXLocalKit\tests\__init__.py
E:\AppProject\TDXLocalKit\tests\unit\__init__.py
```

下一阶段 Phase 1.3 将继续实现底层 Reader 与格式工具，包括二进制读取、文本读取、编码 fallback 和定长记录工具。

---

## 4. 当前开发目标

当前优先目标：

```text
Phase 1.3：Reader 与格式工具
```

初步目标：

```text
1. 完善 io/filesystem.py 中通用文件辅助函数；
2. 实现 io/binary_reader.py；
3. 实现 io/text_reader.py；
4. 实现 io/encoding.py；
5. 实现 formats/fixed_binary.py；
6. 实现 formats/ini_like.py；
7. 实现 formats/kline_binary.py；
8. 编写对应单元测试；
9. 为后续 TNF、DAY、needini parser 提供底层读取能力。
```

---

## 5. 已完成内容

| 日期 | 内容 | 相关文件 |
|---|---|---|
| 2026-07-02 | 完成项目总体架构设计 | `E:\AppProject\TDXLocalKit\docs\01-architecture\architecture.md` |
| 2026-07-02 | 完成对外 API 草案 | `E:\AppProject\TDXLocalKit\docs\01-architecture\api-design.md` |
| 2026-07-02 | 完成数据模型草案 | `E:\AppProject\TDXLocalKit\docs\01-architecture\data-models.md` |
| 2026-07-02 | 完成开发规范 | `E:\AppProject\TDXLocalKit\docs\02-development\development-guideline.md` |
| 2026-07-02 | 完成扩展指南 | `E:\AppProject\TDXLocalKit\docs\02-development\extension-guide.md` |
| 2026-07-02 | 完成测试策略 | `E:\AppProject\TDXLocalKit\docs\05-testing\testing-strategy.md` |
| 2026-07-02 | 完成路线图 | `E:\AppProject\TDXLocalKit\docs\00-context\roadmap.md` |
| 2026-07-02 | 完成核心 ADR 0001-0006 | `E:\AppProject\TDXLocalKit\docs\04-adr\` |
| 2026-07-02 | 完成第一批文件格式说明 | `E:\AppProject\TDXLocalKit\docs\03-file-format-specs\` |
| 2026-07-02 | 建立长期文档跟踪机制 | `E:\AppProject\TDXLocalKit\docs\00-context\project-status.md` 等 |
| 2026-07-02 | 补充可执行开发计划 | `E:\AppProject\TDXLocalKit\docs\00-context\dev-plan.md` |
| 2026-07-02 | 补充任务看板 | `E:\AppProject\TDXLocalKit\docs\00-context\task-board.md` |
| 2026-07-02 | 补充 AI 交接文档 | `E:\AppProject\TDXLocalKit\docs\00-context\ai-handoff.md` |
| 2026-07-02 | 补充实现笔记 | `E:\AppProject\TDXLocalKit\docs\00-context\implementation-notes.md` |
| 2026-07-02 | 补充已知问题文档 | `E:\AppProject\TDXLocalKit\docs\00-context\known-issues.md` |
| 2026-07-02 | 补充 Repository 设计 | `E:\AppProject\TDXLocalKit\docs\01-architecture\repository-design.md` |
| 2026-07-02 | 补充导出设计 | `E:\AppProject\TDXLocalKit\docs\01-architecture\export-design.md` |
| 2026-07-02 | 补充日志与 warning 设计 | `E:\AppProject\TDXLocalKit\docs\01-architecture\logging-design.md` |
| 2026-07-02 | 补充严格模式设计 | `E:\AppProject\TDXLocalKit\docs\01-architecture\strict-mode.md` |
| 2026-07-02 | 补充 Schema 策略 | `E:\AppProject\TDXLocalKit\docs\01-architecture\schema-policy.md` |
| 2026-07-02 | 补充 fixture 策略 | `E:\AppProject\TDXLocalKit\docs\05-testing\fixture-policy.md` |
| 2026-07-02 | 补充兼容性策略 | `E:\AppProject\TDXLocalKit\docs\01-architecture\compatibility.md` |
| 2026-07-02 | 补充发布流程 | `E:\AppProject\TDXLocalKit\docs\02-development\release-process.md` |
| 2026-07-02 | 补充性能基准策略 | `E:\AppProject\TDXLocalKit\docs\05-testing\performance-baseline.md` |
| 2026-07-02 | 补充 API 稳定性策略 | `E:\AppProject\TDXLocalKit\docs\02-development\api-stability-policy.md` |
| 2026-07-02 | 补充 CI 策略 | `E:\AppProject\TDXLocalKit\docs\02-development\ci.md` |
| 2026-07-02 | 初始化 Python 工程骨架 | `E:\AppProject\TDXLocalKit\pyproject.toml` |
| 2026-07-02 | 创建基础包结构 | `E:\AppProject\TDXLocalKit\tdxlocalkit\` |
| 2026-07-02 | 创建测试目录结构 | `E:\AppProject\TDXLocalKit\tests\` |
| 2026-07-02 | 实现核心错误体系 | `E:\AppProject\TDXLocalKit\tdxlocalkit\core\errors.py` |
| 2026-07-02 | 实现 CrackStatus / FieldConfidence / FileFormat / ApiStability | `E:\AppProject\TDXLocalKit\tdxlocalkit\core\confidence.py` |
| 2026-07-02 | 实现 FileSpec | `E:\AppProject\TDXLocalKit\tdxlocalkit\core\filespec.py` |
| 2026-07-02 | 实现 ParseResult / ParseWarning / ParseError | `E:\AppProject\TDXLocalKit\tdxlocalkit\core\result.py` |
| 2026-07-02 | 实现 Parser 抽象 | `E:\AppProject\TDXLocalKit\tdxlocalkit\core\parser.py` |
| 2026-07-02 | 实现 FileSpecRegistry | `E:\AppProject\TDXLocalKit\tdxlocalkit\core\registry.py` |
| 2026-07-02 | 实现 Market | `E:\AppProject\TDXLocalKit\tdxlocalkit\domain\common\market.py` |
| 2026-07-02 | 实现 SecurityId | `E:\AppProject\TDXLocalKit\tdxlocalkit\domain\common\security_id.py` |
| 2026-07-02 | 编写核心类型单元测试 | `E:\AppProject\TDXLocalKit\tests\unit\core\`、`E:\AppProject\TDXLocalKit\tests\unit\domain\common\` |
| 2026-07-02 | 补全 Phase 0.5 历史 session 记录 | `E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-02-phase-0.5-doc-system.md` |
| 2026-07-02 | 补全 Phase 1.1 历史 session 记录 | `E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-02-phase-1.1-core-types.md` |
| 2026-07-02 | 建立 session-log 会话索引 | `E:\AppProject\TDXLocalKit\docs\00-context\session-log.md` |
| 2026-07-03 | 完成 Phase 1.2 TDX 根目录识别 | `E:\AppProject\TDXLocalKit\tdxlocalkit\io\path_resolver.py` |
| 2026-07-03 | 实现路径规范化工具 | `E:\AppProject\TDXLocalKit\tdxlocalkit\io\filesystem.py` |
| 2026-07-03 | 实现 TdxRootCandidate / TdxRootDiagnosticReport / TdxRootDiagnostic / TdxRootLocator | `E:\AppProject\TDXLocalKit\tdxlocalkit\io\path_resolver.py` |
| 2026-07-03 | 编写根目录识别单元测试并通过 | `E:\AppProject\TDXLocalKit\tests\unit\io\test_path_resolver.py` |
| 2026-07-03 | 修复 pytest 收集 `io` 目录与标准库 `io` 冲突问题 | `E:\AppProject\TDXLocalKit\tests\__init__.py`、`E:\AppProject\TDXLocalKit\tests\unit\__init__.py` |

---

## 6. 正在进行

| 任务 ID | 任务 | 状态 | 备注 |
|---|---|---|---|
| P1.3-001 | 完善 `io/filesystem.py` 文件存在性与大小检查 | Todo | Phase 1.2 已实现 `normalize_path()`，Phase 1.3 继续补充文件读取辅助 |
| P1.3-002 | 实现 `io/binary_reader.py` | Todo | 为 TNF、DAY 等二进制 parser 提供读取能力 |
| P1.3-003 | 实现 `io/text_reader.py` | Todo | 为 needini、cfg 等文本 parser 提供读取能力 |
| P1.3-004 | 实现 `io/encoding.py` | Todo | 实现 GBK / UTF-8 等编码 fallback |
| P1.3-005 | 实现 `formats/fixed_binary.py` | Todo | 定长二进制记录工具 |
| P1.3-006 | 实现 `formats/ini_like.py` | Todo | INI 风格文本工具 |
| P1.3-007 | 实现 `formats/kline_binary.py` | Todo | K 线二进制格式辅助 |

---

## 7. 下一步任务

下一步进入 Phase 1.3 的具体实现：

```text
1. 检查并扩展 E:\AppProject\TDXLocalKit\tdxlocalkit\io\filesystem.py；
2. 创建 E:\AppProject\TDXLocalKit\tdxlocalkit\io\binary_reader.py；
3. 创建 E:\AppProject\TDXLocalKit\tdxlocalkit\io\text_reader.py；
4. 创建 E:\AppProject\TDXLocalKit\tdxlocalkit\io\encoding.py；
5. 创建 E:\AppProject\TDXLocalKit\tdxlocalkit\formats\__init__.py；
6. 创建 E:\AppProject\TDXLocalKit\tdxlocalkit\formats\fixed_binary.py；
7. 创建 E:\AppProject\TDXLocalKit\tdxlocalkit\formats\ini_like.py；
8. 创建 E:\AppProject\TDXLocalKit\tdxlocalkit\formats\kline_binary.py；
9. 创建对应 tests/unit/io/ 与 tests/unit/formats/ 测试；
10. 验证文件不存在时使用项目自定义错误；
11. 验证固定记录文件大小校验；
12. 验证文本编码 fallback warning；
13. 更新技术文档和上下文文档。
```

---

## 8. 当前阻塞问题

| 问题 | 影响 | 当前处理建议 |
|---|---|---|
| `io/path_resolver.py` 已完成初版 | 原阻塞已解除 | Phase 1.2 已完成并测试通过 |
| 根目录识别 fixture 已通过 pytest `tmp_path` 动态构造 | 原阻塞已解除 | 后续如需集成测试可增加固定 fixture |
| 中文路径已通过单元测试验证 | 原阻塞已解除 | 后续真实样本再补充覆盖 |
| strict 模式路径行为已落地 | 原阻塞已解除 | `strict=True` 不自动修正已测试 |
| 尚未实现 TdxLocal | 高层入口暂不可用 | Phase 1.7 实现 |
| Phase 1.1 本地测试命令输出未在上下文中提供 | 已被本轮完整测试覆盖部分缓解 | 本轮 `pytest`、`ruff check .`、`ruff format --check .` 已通过 |
| `ParseResult.to_pandas()` / `to_polars()` / `to_arrow()` 引用的 export 模块尚未实现 | 若提前调用会出现导入错误 | Phase 3 实现导出层前，测试中不要调用这些方法 |
| Reader 与格式工具尚未实现 | 后续 parser 暂无法开发 | Phase 1.3 优先实现 |

---

## 9. 项目关键约束

后续所有开发必须遵守：

1. Parser 默认返回 `ParseResult`；
2. Parser 和 domain 层不得强制依赖 pandas；
3. pandas、polars、arrow 只能作为可选依赖；
4. 未知字段不得丢弃；
5. 所有跨文件关联必须使用 `SecurityId`；
6. `SecurityId` 标准字符串为 `sh.600519`；
7. 不得只用 6 位代码作为证券唯一标识；
8. TDX 根目录名称不固定；
9. TDX 根目录通过 `T0002/hq_cache/` 和 `vipdoc/` 识别；
10. FileSpec 中的路径必须是相对 TDX 根目录的路径；
11. parser 层不得做根目录自动识别；
12. 根目录识别属于 `tdxlocalkit/io/path_resolver.py`；
13. 重大架构变化必须新增 ADR；
14. 新增 parser 必须有 FileSpec、测试和文件格式文档；
15. 自动路径修正必须使用 `TdxRootWarning`；
16. 无效路径不得抛裸 `FileNotFoundError`；
17. 多候选根目录不得自动选择；
18. 每轮开发结束前必须更新 `session-log.md`；
19. 每轮开发结束前必须创建或更新对应 `docs/06-sessions/*.md` 会话记录。

---

## 10. 当前文档阅读顺序

如果上下文丢失，后续开发者或 AI 应按以下顺序阅读：

```text
1. E:\AppProject\TDXLocalKit\docs\00-context\project-status.md
2. E:\AppProject\TDXLocalKit\docs\00-context\ai-handoff.md
3. E:\AppProject\TDXLocalKit\docs\00-context\task-board.md
4. E:\AppProject\TDXLocalKit\docs\00-context\dev-plan.md
5. E:\AppProject\TDXLocalKit\docs\00-context\next-action.md
6. E:\AppProject\TDXLocalKit\docs\00-context\session-log.md
7. E:\AppProject\TDXLocalKit\docs\00-context\implementation-notes.md
8. E:\AppProject\TDXLocalKit\docs\00-context\known-issues.md
9. E:\AppProject\TDXLocalKit\docs\01-architecture\architecture.md
10. E:\AppProject\TDXLocalKit\docs\01-architecture\strict-mode.md
11. E:\AppProject\TDXLocalKit\docs\01-architecture\compatibility.md
12. E:\AppProject\TDXLocalKit\docs\01-architecture\logging-design.md
13. E:\AppProject\TDXLocalKit\docs\02-development\development-guideline.md
14. E:\AppProject\TDXLocalKit\docs\05-testing\testing-strategy.md
15. E:\AppProject\TDXLocalKit\docs\04-adr\0006-tdx-root-auto-locate.md
16. E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-02-phase-0.5-doc-system.md
17. E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-02-phase-1.1-core-types.md
18. E:\AppProject\TDXLocalKit\docs\06-sessions\2026-07-03-phase-1.2-root-locator.md
```

---

## 11. 下一轮 AI 接续提示

下一轮 AI 应基于以下目标继续：

```text
当前项目已完成 Phase 1.2：TDX 根目录识别。

已实现：
1. tdxlocalkit/io/__init__.py；
2. tdxlocalkit/io/filesystem.py；
3. tdxlocalkit/io/path_resolver.py；
4. tests/unit/io/test_path_resolver.py；
5. normalize_path；
6. TdxRootCandidate；
7. TdxRootDiagnosticReport；
8. TdxRootDiagnostic；
9. TdxRootLocator；
10. 向上搜索最多 4 级；
11. 向下搜索直接子目录 1 层；
12. 自动修正 TdxRootWarning；
13. 多候选 TdxRootAmbiguousError；
14. 找不到 TdxRootNotFoundError；
15. strict=True；
16. auto_locate=False；
17. 根目录名称不固定；
18. 中文路径测试。

本轮测试结果：
pytest：45 passed
ruff check .：All checks passed
ruff format --check .：26 files already formatted

请继续 Phase 1.3：Reader 与格式工具。
优先实现 io/binary_reader.py、io/text_reader.py、io/encoding.py 和 formats/fixed_binary.py。
不要实现 TNF parser、DAY parser 或 TdxLocal。
```

---

## 12. Phase 1.2 验证结果

本轮 Phase 1.2 完成后的本地验证结果：

```text
pytest：45 passed in 0.67s
ruff check .：All checks passed!
ruff format --check .：26 files already formatted
```

说明：

```text
代码测试通过；
lint 检查通过；
格式检查通过。
```

---

## 13. 更新规则

1. 每次开发会话结束前必须更新本文件；
2. 如果当前阶段变化，必须更新“当前阶段”；
3. 如果完成任务，必须更新“已完成内容”和“正在进行”；
4. 如果出现阻塞，必须记录在“当前阻塞问题”；
5. 如果下一步发生变化，必须更新“下一步任务”；
6. 每轮开发结束前必须更新 `E:\AppProject\TDXLocalKit\docs\00-context\session-log.md`；
7. 每轮开发结束前必须创建或更新对应 `E:\AppProject\TDXLocalKit\docs\06-sessions\*.md`；
8. 历史追溯 session 必须标注为“历史追溯”；
9. 实际开发 session 必须标注为“实际开发”。

