# TDXLocalKit 任务看板

> 本文档用于跟踪 TDXLocalKit 的实际开发任务。  
> `roadmap.md` 负责阶段方向，`dev-plan.md` 负责开发计划，本文档负责任务状态。  
> 每轮开发结束前必须更新。

---

## 1. 状态定义

| 状态 | 含义 |
|---|---|
| Todo | 待开始 |
| In Progress | 正在进行 |
| Blocked | 阻塞 |
| Review | 待检查或待测试 |
| Done | 已完成 |
| Deferred | 延后 |
| Cancelled | 取消 |

---

## 2. 优先级定义

| 优先级 | 含义 |
|---|---|
| P0 | 核心必须 |
| P1 | 重要功能 |
| P2 | 增强功能 |
| P3 | 长期规划 |

---

## 3. Phase 0.5：工程初始化与文档补全

| ID | 任务 | 状态 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| P0.5-001 | 新增 `project-status.md` | Done | P0 | 无 | 能说明当前项目状态 |
| P0.5-002 | 新增 `dev-plan.md` | Done | P0 | 无 | 能指导阶段开发顺序 |
| P0.5-003 | 新增 `task-board.md` | Done | P0 | 无 | 能跟踪任务状态 |
| P0.5-004 | 新增 `ai-handoff.md` | Done | P0 | 无 | 能支持 AI 上下文恢复 |
| P0.5-005 | 新增 `implementation-notes.md` | Done | P0 | 无 | 能记录实现笔记 |
| P0.5-006 | 新增 `known-issues.md` | Done | P0 | 无 | 能记录待确认问题 |
| P0.5-007 | 新增 `repository-design.md` | Done | P1 | 无 | Repository 边界明确 |
| P0.5-008 | 新增 `export-design.md` | Done | P1 | 无 | 导出策略明确 |
| P0.5-009 | 新增 `logging-design.md` | Done | P1 | 无 | 日志和 warning 策略明确 |
| P0.5-010 | 新增 `strict-mode.md` | Done | P1 | 无 | strict 行为明确 |
| P0.5-011 | 新增 `schema-policy.md` | Done | P1 | 无 | 字段稳定策略明确 |
| P0.5-012 | 新增 `fixture-policy.md` | Done | P1 | 无 | 测试样本策略明确 |
| P0.5-013 | 新增 `compatibility.md` | Done | P1 | 无 | 兼容性目标明确 |
| P0.5-014 | 新增 `release-process.md` | Done | P2 | 无 | 发布流程明确 |
| P0.5-015 | 新增 `performance-baseline.md` | Done | P2 | 无 | 性能基准记录方式明确 |
| P0.5-016 | 新增 `api-stability-policy.md` | Done | P1 | 无 | API 稳定性规则明确 |
| P0.5-017 | 新增 `ci.md` | Done | P1 | 无 | CI 策略明确 |
| P0.5-018 | 更新 `docs/README.md` 文档索引 | Done | P0 | P0.5-001 至 P0.5-017 | 新文档均被索引 |
| P0.5-019 | 初始化 `pyproject.toml` | Done | P0 | 文档补全 | `pip install -e .` 成功 |
| P0.5-020 | 创建基础包目录 | Done | P0 | P0.5-019 | `import tdxlocalkit` 成功 |
| P0.5-021 | 配置 pytest | Done | P0 | P0.5-019 | `pytest` 可运行 |
| P0.5-022 | 配置 ruff | Done | P1 | P0.5-019 | `ruff check` 可运行 |
| P0.5-023 | 配置 mypy 或 pyright | Done | P2 | P0.5-019 | mypy 配置已写入 `pyproject.toml` |
| P0.5-024 | 建立 `session-log.md` 会话索引 | Done | P0 | P0.5-001 至 P0.5-017 | 可索引历史和后续会话 |
| P0.5-025 | 补全 Phase 0.5 历史 session | Done | P0 | P0.5-024 | `2026-07-02-phase-0.5-doc-system.md` 已创建 |
| P0.5-026 | 补全 Phase 1.1 历史 session | Done | P0 | P0.5-024 | `2026-07-02-phase-1.1-core-types.md` 已创建 |

---

## 4. Phase 1.1：核心类型与错误体系

| ID | 任务 | 状态 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| P1.1-001 | 实现 `core/errors.py` | Done | P0 | P0.5 | 错误类型测试通过 |
| P1.1-002 | 实现 `core/confidence.py` | Done | P0 | P1.1-001 | CrackStatus/FieldConfidence 测试通过 |
| P1.1-003 | 实现 `core/filespec.py` | Done | P0 | P1.1-002 | FileSpec 测试通过 |
| P1.1-004 | 实现 `core/result.py` | Done | P0 | P1.1-003 | ParseResult 测试通过 |
| P1.1-005 | 实现 `core/parser.py` | Done | P0 | P1.1-004 | Parser 抽象可继承 |
| P1.1-006 | 实现 `core/registry.py` | Done | P1 | P1.1-003 | FileSpec 可注册查询 |
| P1.1-007 | 实现 `domain/common/market.py` | Done | P0 | P1.1-001 | Market 转换测试通过 |
| P1.1-008 | 实现 `domain/common/security_id.py` | Done | P0 | P1.1-007 | SecurityId 全输入格式测试通过 |
| P1.1-009 | 编写核心类型单元测试 | Done | P0 | P1.1-001 至 P1.1-008 | pytest 通过 |
| P1.1-010 | 更新实现笔记 | Done | P1 | P1.1-009 | `implementation-notes.md` 已记录 |

---

## 5. Phase 1.2：TDX 根目录识别

| ID | 任务 | 状态 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| P1.2-001 | 实现路径规范化工具 | Done | P0 | P1.1 | 支持 `~`、相对路径、空格、Path |
| P1.2-002 | 实现 `TdxRootCandidate` | Done | P0 | P1.2-001 | 候选结构测试通过 |
| P1.2-003 | 实现 `TdxRootLocator.is_valid_root` | Done | P0 | P1.2-002 | 强特征识别测试通过 |
| P1.2-004 | 实现向上搜索 | Done | P0 | P1.2-003 | 子目录自动修正测试通过 |
| P1.2-005 | 实现向下搜索 | Done | P0 | P1.2-003 | 父目录搜索测试通过 |
| P1.2-006 | 实现多候选报错 | Done | P0 | P1.2-005 | AmbiguousError 测试通过 |
| P1.2-007 | 实现路径诊断 | Done | P1 | P1.2-003 | 诊断报告包含缺失特征 |
| P1.2-008 | 编写根目录识别测试 | Done | P0 | P1.2-001 至 P1.2-007 | 单元测试通过 |
| P1.2-009 | 测试 strict=True 行为 | Done | P0 | P1.2-003 | strict 下不自动修正 |
| P1.2-010 | 测试根目录名称不固定 | Done | P0 | P1.2-003 | 中文名、随机名均可识别 |
| P1.2-011 | 更新实现笔记 | Done | P1 | P1.2-008 | 已记录根目录识别实现细节 |

---

## 6. Phase 1.3：Reader 与格式工具

| ID | 任务 | 状态 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| P1.3-001 | 实现 `io/filesystem.py` | Todo | P0 | P1.1 | 文件存在性与大小检查通过 |
| P1.3-002 | 实现 `io/binary_reader.py` | Todo | P0 | P1.3-001 | 固定记录读取测试通过 |
| P1.3-003 | 实现 `io/text_reader.py` | Todo | P0 | P1.3-001 | 编码回退测试通过 |
| P1.3-004 | 实现 `io/encoding.py` | Todo | P1 | P1.3-003 | GBK/UTF-8 fallback 测试通过 |
| P1.3-005 | 实现 `formats/fixed_binary.py` | Todo | P0 | P1.3-002 | 文件长度校验测试通过 |
| P1.3-006 | 实现 `formats/ini_like.py` | Todo | P1 | P1.3-003 | INI 样式解析测试通过 |
| P1.3-007 | 实现 `formats/kline_binary.py` | Todo | P1 | P1.3-002 | K 线基础结构测试通过 |

> Phase 1.2 已完成。下一轮开发应从本阶段开始，优先实现底层 Reader 与通用格式工具。

---

## 7. Phase 1.4：TNF parser

| ID | 任务 | 状态 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| P1.4-001 | 实现 `security/models.py` | Todo | P0 | P1.1 | Security 模型可用 |
| P1.4-002 | 实现 `security/enums.py` | Todo | P1 | P1.4-001 | SecurityType 初版可用 |
| P1.4-003 | 实现 `security/spec.py` | Todo | P0 | P1.1 | TNF FileSpec 可用 |
| P1.4-004 | 实现 `TnfParser` | Todo | P0 | P1.3 | 可解析 code/name |
| P1.4-005 | 实现 `classifier.py` 初版 | Todo | P1 | P1.4-004 | 可基础分类 |
| P1.4-006 | 编写 TNF 单元测试 | Todo | P0 | P1.4-004 | 测试通过 |
| P1.4-007 | 更新 TNF 实现笔记 | Todo | P1 | P1.4-006 | 已记录字段偏移和未知字段 |

---

## 8. Phase 1.5：DAY parser

| ID | 任务 | 状态 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| P1.5-001 | 实现 `marketdata/models.py` | Todo | P0 | P1.1 | KLineRecord 可用 |
| P1.5-002 | 实现 `marketdata/spec.py` | Todo | P0 | P1.1 | DAY FileSpec 可用 |
| P1.5-003 | 实现 `DayParser.parse` | Todo | P0 | P1.3 | 可解析全量记录 |
| P1.5-004 | 实现 `read_last` | Todo | P0 | P1.5-003 | last N 测试通过 |
| P1.5-005 | 实现 `read_range` | Todo | P1 | P1.5-003 | 日期范围测试通过 |
| P1.5-006 | 编写 DAY 单元测试 | Todo | P0 | P1.5-003 | 测试通过 |

---

## 9. Phase 1.6：needini parser 与 calendar service

| ID | 任务 | 状态 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| P1.6-001 | 实现 `calendar/models.py` | Todo | P0 | P1.1 | Holiday 模型可用 |
| P1.6-002 | 实现 `calendar/spec.py` | Todo | P0 | P1.1 | needini FileSpec 可用 |
| P1.6-003 | 实现 `NeedIniParser` | Todo | P0 | P1.3 | 节假日可解析 |
| P1.6-004 | 实现 `CalendarService` | Todo | P0 | P1.6-003 | 交易日判断可用 |
| P1.6-005 | 编写日历测试 | Todo | P0 | P1.6-004 | 测试通过 |

---

## 10. Phase 1.7：TdxLocal 最小入口

| ID | 任务 | 状态 | 优先级 | 依赖 | 验收标准 |
|---|---|---|---|---|---|
| P1.7-001 | 实现 `client/context.py` | Todo | P0 | P1.2 | 上下文保存 root |
| P1.7-002 | 实现 `client/local.py` | Todo | P0 | P1.2 | TdxLocal 可初始化 |
| P1.7-003 | 实现 securities facade 初版 | Todo | P0 | P1.4 | securities API 可用 |
| P1.7-004 | 实现 marketdata facade 初版 | Todo | P0 | P1.5 | daily API 可用 |
| P1.7-005 | 实现 calendar facade 初版 | Todo | P0 | P1.6 | calendar API 可用 |
| P1.7-006 | 编写 TdxLocal 集成测试 | Todo | P0 | P1.7-001 至 P1.7-005 | 集成测试通过 |

---

## 11. 任务更新规则

1. 每次开发开始前先查看本文档；
2. 每完成一个任务立即更新状态；
3. 新发现任务必须追加，不得只记录在对话中；
4. 被推迟任务标记 `Deferred`，不得删除；
5. 被取消任务标记 `Cancelled`，不得删除；
6. 阻塞任务必须在 `known-issues.md` 中同步记录；
7. 阶段完成后必须更新 `project-status.md`；
8. 每轮开发结束前必须更新 `ai-handoff.md`。
9. 每轮开发结束前必须创建或更新对应的 `docs/06-sessions/*.md`；
10. 每轮开发结束前必须更新 `docs/00-context/session-log.md`；
11. 历史追溯 session 必须标注为 `历史追溯`；
12. 实际开发 session 必须标注为 `实际开发`。
