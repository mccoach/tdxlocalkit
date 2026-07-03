# TDXLocalKit 已知问题与待确认事项

> 本文件记录项目开发过程中的已知问题、风险、待确认字段、阻塞事项和后续验证任务。  
> 问题不得只存在于对话中，必须同步记录到本文档。

---

## 1. 状态定义

| 状态 | 含义 |
|---|---|
| Open | 待处理 |
| Investigating | 调查中 |
| Blocked | 阻塞 |
| Deferred | 延后 |
| Resolved | 已解决 |
| Won't Fix | 不处理 |

---

## 2. 优先级定义

| 优先级 | 含义 |
|---|---|
| P0 | 阻塞核心功能 |
| P1 | 影响重要功能 |
| P2 | 可后续完善 |
| P3 | 长期观察 |

---

## 3. 当前已知问题

| ID | 问题 | 状态 | 优先级 | 影响 | 当前建议 |
|---|---|---|---|---|---|
| KI-001 | Python 工程已初始化 | Resolved | P0 | 原阻塞已解除 | 已创建 `pyproject.toml`、包结构和测试目录 |
| KI-002 | 构建工具已初步确定 | Resolved | P1 | 原打包配置问题已解除 | 当前采用 `hatchling`，如未来更换需新增 ADR |
| KI-003 | 类型检查工具已初步配置 | Resolved | P2 | 原 CI 策略问题部分解除 | 当前 `pyproject.toml` 已配置 mypy；严格程度后续可调整 |
| KI-004 | 测试样本尚未准备 | Open | P0 | parser 无法真实验证 | 先 synthetic fixture，后真实脱敏样本 |
| KI-005 | TNF 字段偏移未完全确认 | Open | P1 | 影响证券档案完整字段 | 初版只解析 code/name 并保留 unknown |
| KI-006 | DAY 第 8 字段含义未知 | Open | P2 | 影响字段解释 | 保留为 `unknown_8` |
| KI-007 | DAY 成交量单位需确认 | Open | P2 | 影响业务语义 | raw 和模型字段同时保留 |
| KI-008 | needini 是否包含调休交易日未知 | Open | P2 | 影响交易日判断 | 初版仅使用 weekend + holiday |
| KI-009 | base.dbf 字段单位不完全确认 | Open | P2 | 影响基本面解释 | 字段标注 INFERRED |
| KI-010 | DBF reader 依赖虽已配置 extras，但正式策略未 ADR 化 | Open | P1 | 影响 base.dbf 实现 | 当前 `dbfread` 已作为可选依赖配置；实现前仍建议新增 ADR 或实现记录 |
| KI-011 | gbbq Blowfish 密钥版本差异未知 | Open | P1 | 影响除权除息解析 | 后续样本验证 |
| KI-012 | gbbq category values 字段含义需确认 | Open | P1 | 影响复权计算 | 先保留 raw values |
| KI-013 | 复权公式和边界场景未定 | Open | P1 | 影响 adjusted API | 实现前新增 ADR |
| KI-014 | pandas 导出 unknown 字段展开方式未定 | Open | P2 | 影响 DataFrame schema | 在 export-design.md 记录策略 |
| KI-015 | 缓存策略未定 | Deferred | P2 | 影响性能优化 | Phase 4 前新增 ADR |
| KI-016 | CLI 是否纳入正式包未定 | Deferred | P3 | 影响生态工具 | Phase 5 前决策 |
| KI-017 | Phase 1.1 本地测试运行结果未在上下文中提供终端输出 | Resolved | P1 | 已由本轮完整测试覆盖部分缓解 | 2026-07-03 本轮运行 `pytest` 结果为 45 passed，`ruff check .` 和 `ruff format --check .` 均通过 |
| KI-018 | `ParseResult.to_pandas()` / `to_polars()` / `to_arrow()` 引用的 export 模块尚未实现 | Open | P2 | 若用户提前调用会触发导入错误 | Phase 3 实现导出层前，测试中不要调用这些方法；或后续添加清晰 OptionalDependencyError |
| KI-019 | `io/path_resolver.py` 尚未实现 | Resolved | P0 | 原阻塞已解除 | Phase 1.2 已实现 `TdxRootLocator`、`TdxRootDiagnostic` 和相关测试 |
| KI-020 | 根目录识别 fixture 尚未实现 | Resolved | P0 | 原阻塞已解除 | Phase 1.2 使用 pytest `tmp_path` 动态构造目录并完成测试 |
| KI-021 | strict 模式根目录行为尚未代码落地 | Resolved | P0 | 原阻塞已解除 | `strict=True` 不自动修正已实现并测试 |
| KI-022 | Reader 与格式工具尚未实现 | Resolved | P0 | 原阻塞已解除 | Phase 1.3 已实现 `binary_reader.py`、`text_reader.py`、`encoding.py`、`formats/fixed_binary.py`、`formats/ini_like.py` 和 `formats/kline_binary.py`，测试通过 |
| KI-023 | TNF parser 尚未实现 | Open | P0 | 证券档案解析暂不可用，后续 DAY、Repository 和高层 API 缺少证券基础信息 | Phase 1.4 优先实现 `domain/security` 模块、TNF FileSpec、TnfParser、Security 模型和测试 |

---

## 4. 文件格式待确认事项

### 4.1 TNF

| 问题 | 当前策略 |
|---|---|
| `type_val` 完整枚举 | 暂标记 INFERRED |
| 拼音字段偏移 | 暂不作为强字段 |
| 昨收价字段偏移与单位 | 暂不作为强字段 |
| 未知字段含义 | 全部保留到 `unknown` |

---

### 4.2 DAY

| 问题 | 当前策略 |
|---|---|
| 第 8 字段含义 | 保留为 `unknown_8` |
| 成交量单位 | raw 和转换字段同时保留 |
| 北交所文件是否完全一致 | 增加 fixture 后验证 |
| 停牌日是否存在记录 | 后续真实样本验证 |

---

### 4.3 needini

| 问题 | 当前策略 |
|---|---|
| 是否存在调休交易日 | 初版不支持 |
| 是否存在半日市 | 初版不支持 |
| 缺失文件时默认策略 | 高层 API 可选择 error，服务层可配置 fallback |

---

### 4.4 base.dbf

| 问题 | 当前策略 |
|---|---|
| `GJG` 字段含义 | 放入 unknown |
| `ZGG` 字段含义 | 放入 unknown |
| 股本单位 | 标注 INFERRED |
| 行业地域映射关系 | 后续与 block/base 关联验证 |

---

### 4.5 gbbq

| 问题 | 当前策略 |
|---|---|
| 所有 category 含义 | 未知 category 保留并 warning |
| values 字段单位 | 保留 raw values |
| 不同版本密钥是否变化 | 后续样本验证 |
| 复权计算细节 | 单独设计并新增 ADR |

---

## 5. 工程化状态

| 项目 | 当前状态 | 说明 |
|---|---|---|
| Python 最低版本 | 已确定初版 | `>=3.10` |
| 构建工具 | 已确定初版 | 当前采用 `hatchling` |
| Lint 工具 | 已确定初版 | 当前采用 `ruff` |
| 测试工具 | 已确定初版 | 当前采用 `pytest` |
| 类型检查 | 已配置初版 | 当前采用 `mypy` 配置，严格程度后续可调整 |
| CI | 策略已设计，配置文件尚未提供 | 初期使用 quick test + lint |
| 文档站 | Deferred | 后期考虑 MkDocs |
| 发布流程 | 已设计 | 见 release-process 文档 |

---

## 6. 问题处理规则

1. 发现问题必须新增记录；
2. 已解决问题不得删除，应标记 `Resolved`；
3. 如果问题导致任务无法继续，应同步在 `task-board.md` 标记 `Blocked`；
4. 如果问题影响架构，应新增 ADR；
5. 如果问题影响文件格式，应更新对应 `file-format-specs/`；
6. 如果问题影响 API，应更新 `api-design.md`。
