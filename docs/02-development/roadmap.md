# TDXLocalKit 路线图

> 本文档描述 TDXLocalKit 的阶段性开发计划、优先级、里程碑和后续演进方向。路线图可随项目进展调整，重大方向变化应记录 ADR。

---

## 1. 项目阶段划分

TDXLocalKit 按以下阶段推进：

| 阶段 | 目标 |
|---|---|
| Phase 0 | 技术文档、架构设计、文件格式整理 |
| Phase 1 | 核心框架与基础解析器 |
| Phase 2 | 高层 API 与领域服务 |
| Phase 3 | 复权、批量读取、导出能力 |
| Phase 4 | 缓存、存储、性能优化 |
| Phase 5 | 扩展文件格式与生态工具 |

---

## 2. Phase 0：技术文档与架构设计

### 2.1 目标

建立项目长期开发基准，明确：

1. 项目定位；
2. 模块边界；
3. 文件格式规范；
4. 数据模型；
5. API 设计；
6. 测试策略；
7. ADR 决策记录；
8. 路径识别与根目录容错策略。

---

### 2.2 工作项

| 工作项 | 状态 |
|---|---|
| 编写 `architecture.md` | 已规划 |
| 编写 `development-guideline.md` | 已规划 |
| 编写 `api-design.md` | 已规划 |
| 编写 `data-models.md` | 已规划 |
| 编写 `extension-guide.md` | 已规划 |
| 编写 `testing-strategy.md` | 已规划 |
| 编写 `file-format-specs/` | 已规划 |
| 编写 ADR | 已规划 |
| 明确 `SecurityId` 标准格式 | 已决策 |
| 明确 TDX 根目录识别机制 | 已决策 |

---

### 2.3 退出标准

Phase 0 完成应满足：

1. `docs/` 目录结构完整；
2. 核心文档均已存在；
3. 已知文件格式均有初步文档；
4. 关键 ADR 已记录；
5. 能指导后续代码实现；
6. 对根目录名称不固定的约束已写入文档；
7. SecurityId 格式已统一为 `sh.600519`。

---

## 2A. Phase 0.5：工程初始化与文档补全

### 2A.1 目标

在正式进入核心代码实现前，补齐长期项目所需的工程化基础和连续开发跟踪机制。

本阶段用于解决以下问题：

1. 一次 AI 对话上下文不足；
2. 长期开发需要任务看板；
3. 每轮进展需要可追踪；
4. 后续上下文丢失后需要可恢复；
5. 工程初始化前需要明确工具链；
6. 后续代码、测试、文档、ADR 需要形成闭环。

---

### 2A.2 工作项

| 工作项 | 状态 |
|---|---|
| 新增 `project-status.md` | 已规划 |
| 新增 `dev-plan.md` | 已规划 |
| 新增 `task-board.md` | 已规划 |
| 新增 `ai-handoff.md` | 已规划 |
| 新增 `implementation-notes.md` | 已规划 |
| 新增 `known-issues.md` | 已规划 |
| 新增 `repository-design.md` | 已规划 |
| 新增 `export-design.md` | 已规划 |
| 新增 `logging-design.md` | 已规划 |
| 新增 `strict-mode.md` | 已规划 |
| 新增 `schema-policy.md` | 已规划 |
| 新增 `fixture-policy.md` | 已规划 |
| 新增 `compatibility.md` | 已规划 |
| 新增 `release-process.md` | 已规划 |
| 新增 `performance-baseline.md` | 已规划 |
| 新增 `api-stability-policy.md` | 已规划 |
| 新增 `ci.md` | 已规划 |
| 初始化 `pyproject.toml` | 待开始 |
| 初始化包目录 | 待开始 |
| 配置测试工具 | 待开始 |
| 配置 lint/type check | 待开始 |

---

### 2A.3 退出标准

Phase 0.5 完成应满足：

1. 长期跟踪文档已建立；
2. `docs/README.md` 已索引新增文档；
3. `task-board.md` 已列出 Phase 1.1 任务；
4. `ai-handoff.md` 可用于新对话接续；
5. `project-status.md` 能反映当前状态；
6. Python 工程骨架已创建；
7. `pytest` 可运行；
8. 基础 CI 策略明确。

---

### 2A.4 与 Phase 1 的关系

Phase 0.5 是进入 Phase 1 的前置准备。

只有当文档跟踪机制和工程骨架建立后，才进入：

```text
Phase 1.1：核心类型与错误体系
```

---

## 3. Phase 1：核心框架与基础解析器

### 3.1 目标

实现 TDXLocalKit 的最小可用核心框架，包括：

1. 核心类型；
2. 错误体系；
3. FileSpec；
4. ParseResult；
5. 路径识别；
6. 基础 reader；
7. 第一批 parser。

---

### 3.2 核心模块

优先实现：

```text
tdxlocalkit/
├── core/
├── io/
├── formats/
├── domain/common/
└── client/
```

核心类型包括：

- `Market`
- `SecurityId`
- `FileSpec`
- `ParseResult`
- `CrackStatus`
- `FieldConfidence`
- `TdxError`
- `TdxWarning`

---

### 3.3 根目录识别

实现：

```text
tdxlocalkit/io/path_resolver.py
```

包含：

- `TdxRootLocator`
- `TdxRootDiagnostic`
- `TdxRootCandidate`

要求：

1. 支持路径规范化；
2. 支持当前路径检测；
3. 支持向上搜索；
4. 支持向下搜索一层；
5. 支持多个候选时报错；
6. 不依赖根目录名称；
7. 自动修正时发出 `TdxRootWarning`。

---

### 3.4 第一批 parser

优先实现：

| 文件 | 模块 | 优先级 |
|---|---|---|
| `shs.tnf` / `szs.tnf` / `bjs.tnf` | `domain/security/tnf.py` | P0 |
| `*.day` | `domain/marketdata/day.py` | P0 |
| `needini.dat` | `domain/calendar/needini.py` | P0 |
| `base.dbf` | `domain/fundamental/base_dbf.py` | P1 |
| `tdxzs3.cfg` | `domain/block/tdxzs3.py` | P1 |
| `infoharbor_block.dat` | `domain/block/infoharbor_block.py` | P1 |
| `*.lc1` / `*.lc5` | `domain/marketdata/minute.py` | P1 |
| `gbbq` / `gbbq.map` | `domain/corporate_action/` | P1 |

---

### 3.5 Phase 1 退出标准

1. 可以初始化 `TdxLocal(root)`；
2. 可以自动识别和修正常见错误根目录路径；
3. 可以读取证券档案；
4. 可以读取单证券日线；
5. 可以读取节假日；
6. Parser 返回 `ParseResult`；
7. 不强制依赖 pandas；
8. 单元测试覆盖核心 parser；
9. 文档与实现保持一致。

---

## 4. Phase 2：高层 API 与领域服务

### 4.1 目标

在基础 parser 之上构建高层访问能力。

统一入口：

```python
from tdxlocalkit import TdxLocal

tdx = TdxLocal("D:/your_tdx_path")
```

功能入口：

```python
tdx.securities
tdx.fundamentals
tdx.blocks
tdx.calendar
tdx.actions
tdx.marketdata
```

---

### 4.2 证券基础档案 API

实现：

```python
tdx.securities.all()
tdx.securities.by_market("sh")
tdx.securities.get("sh", "600519")
tdx.securities.get("sh.600519")
tdx.securities.search(name="茅台")
tdx.securities.classify("sh", "600519")
```

---

### 4.3 行情 API

实现：

```python
tdx.marketdata.daily("sh", "600519")
tdx.marketdata.daily("sh.600519")
tdx.marketdata.daily("sh", "600519", start="2020-01-01", end="2025-12-31")
tdx.marketdata.daily("sh", "600519", last=250)

tdx.marketdata.minute("sz", "300760", freq="1m")
tdx.marketdata.minute("sz.300760", freq="5m")
```

---

### 4.4 交易日历 API

实现：

```python
tdx.calendar.holidays()
tdx.calendar.is_holiday("2026-02-06")
tdx.calendar.is_weekend("2026-02-07")
tdx.calendar.is_trading_day("2026-02-06")
tdx.calendar.trading_days("2025-01-01", "2025-12-31")
tdx.calendar.previous_trading_day("2026-02-06")
tdx.calendar.next_trading_day("2026-02-06")
```

---

### 4.5 板块 API

实现：

```python
tdx.blocks.all()
tdx.blocks.definitions()
tdx.blocks.members("880515")
tdx.blocks.of_security("sz", "000001")
tdx.blocks.of_security("sz.000001")
tdx.blocks.by_system("concept")
tdx.blocks.industry_tree(system="tdx")
tdx.blocks.region_map()
```

---

### 4.6 基本面 API

实现：

```python
tdx.fundamentals.all()
tdx.fundamentals.get("sh", "600519")
tdx.fundamentals.get("sh.600519")
tdx.fundamentals.by_market("sz")
```

---

### 4.7 除权除息 API

实现：

```python
tdx.actions.all()
tdx.actions.by_security("sh", "600519")
tdx.actions.by_security("sh.600519")
tdx.actions.dividends("sh", "600519")
tdx.actions.capital_changes("sh", "600519")
tdx.actions.latest_capital("sh", "600519")
```

---

### 4.8 Phase 2 退出标准

1. 高层 API 能覆盖基础查询；
2. 支持 `SecurityId` 标准字符串输入；
3. 支持 market + code 输入；
4. Repository 和 Service 边界清晰；
5. Parser 与高层 API 分离；
6. 错误信息清晰；
7. 集成测试覆盖主要 API。

---

## 5. Phase 3：复权、导出与批量读取

### 5.1 目标

实现面向实际使用的增强能力：

1. 前复权；
2. 后复权；
3. 批量读取；
4. pandas/polars/arrow 导出；
5. 原始 records 与 DataFrame 双模式输出。

---

### 5.2 复权行情

实现：

```python
tdx.marketdata.daily_adjusted("sh", "600519", adjust="qfq")
tdx.marketdata.daily_adjusted("sh", "600519", adjust="hfq")
```

复权计算应基于：

- 日线行情；
- `gbbq` 除权除息；
- 股本变迁；
- 分红送转记录。

要求：

1. 复权计算不得写入 `.day` parser；
2. 复权逻辑放在 `domain/corporate_action/adjust.py` 或 marketdata service；
3. 保留原始行情；
4. 输出复权因子；
5. 支持前复权和后复权。

---

### 5.3 导出能力

实现可选导出：

```python
result.to_pandas()
result.to_polars()
result.to_arrow()
```

或：

```python
from tdxlocalkit.export import to_pandas

df = to_pandas(records)
```

要求：

1. pandas/polars/arrow 为可选依赖；
2. 未安装依赖时给出清晰错误；
3. 核心 parser 不直接 import pandas；
4. 导出字段名与数据模型一致。

---

### 5.4 批量读取

支持：

```python
tdx.marketdata.daily_many(["sh.600519", "sz.000001"])
tdx.marketdata.daily_by_market("sh")
tdx.marketdata.daily_all()
```

注意：

1. 批量读取应支持迭代或分批；
2. 不应默认一次性加载全部分钟线；
3. 对缺失文件应支持 warning 或跳过策略；
4. 应保留失败列表。

---

### 5.5 Phase 3 退出标准

1. 支持日线前复权和后复权；
2. 支持 pandas 导出；
3. 支持至少一种批量读取接口；
4. 可选依赖机制稳定；
5. 复权测试覆盖典型除权除息场景；
6. 性能测试覆盖大文件读取。

---

## 6. Phase 4：缓存、存储与性能优化

### 6.1 目标

提升大规模使用时的性能和可复用性。

---

### 6.2 缓存能力

可考虑：

```text
storage/
├── memory.py
├── sqlite.py
├── duckdb.py
└── parquet.py
```

优先级：

| 能力 | 优先级 |
|---|---|
| 内存缓存 | P0 |
| 文件级 metadata 缓存 | P1 |
| SQLite 缓存 | P2 |
| DuckDB 缓存 | P2 |
| Parquet 导出 | P2 |

---

### 6.3 性能优化方向

1. mmap 读取；
2. iterator 解析；
3. 按日期范围二分定位；
4. 读取最后 N 条；
5. 批量读取并发；
6. 文件 metadata 缓存；
7. 避免重复解析证券档案；
8. 避免重复解析节假日文件。

---

### 6.4 Phase 4 退出标准

1. 大文件读取性能可接受；
2. 支持缓存证券档案；
3. 支持缓存交易日历；
4. 日线读取支持高效 last/range；
5. 性能测试有基准数据；
6. 不牺牲解析正确性。

---

## 7. Phase 5：扩展文件格式与生态工具

### 7.1 目标

扩展更多通达信本地文件，提供更多工具能力。

---

### 7.2 未来文件格式

候选文件：

```text
tdxhy.cfg
tdxchain.cfg
tdxzsbase.cfg
tdxzsbase2.cfg
infoharbor_ex.code
infoharbor_ex.name
.tcu
cw 财务目录
其他 hq_cache 文件
其他 vipdoc 文件
```

---

### 7.3 CLI 工具

可考虑提供：

```bash
tdxlocalkit diagnose D:/your_tdx_path
tdxlocalkit list-securities D:/your_tdx_path
tdxlocalkit inspect-file T0002/hq_cache/shs.tnf
tdxlocalkit export-day D:/your_tdx_path sh.600519 --format csv
```

CLI 第一阶段不是必须，但可作为后续增强。

---

### 7.4 插件机制

暂不在早期引入复杂插件机制。

如果未来需要支持第三方文件解析器，可考虑：

1. FileSpec 注册；
2. Parser 注册；
3. Entry points；
4. 插件稳定性分级；
5. 插件隔离错误处理。

引入插件系统前必须新增 ADR。

---

## 8. 优先级定义

| 优先级 | 含义 |
|---|---|
| P0 | 核心必须，缺失则项目不可用 |
| P1 | 重要功能，第一批可用版本应包含 |
| P2 | 增强功能，可后续迭代 |
| P3 | 长期规划或实验功能 |

---

## 9. 第一版最小可用范围

第一版最小可用范围建议为：

| 能力 | 优先级 |
|---|---|
| `TdxLocal(root)` 初始化 | P0 |
| TDX 根目录识别 | P0 |
| `SecurityId` | P0 |
| `Market` | P0 |
| `ParseResult` | P0 |
| `FileSpec` | P0 |
| TNF 证券档案解析 | P0 |
| DAY 日线解析 | P0 |
| needini 交易日历解析 | P0 |
| 高层 securities API | P1 |
| 高层 daily API | P1 |
| pandas 导出 | P2 |
| 分钟线解析 | P1 |
| gbbq 解析 | P1 |
| 复权计算 | P2 |

---

## 10. 暂不做事项

第一阶段暂不做：

1. 实时行情；
2. 网络下载；
3. 交易接口；
4. 图形界面；
5. 完整数据库系统；
6. 复杂插件系统；
7. 多数据源统一行情；
8. 自动更新通达信数据；
9. 账户相关文件解析；
10. 商业行情源对接。

---

## 11. 风险与应对

### 11.1 文件格式不稳定

风险：

- 不同通达信版本文件格式可能存在差异。

应对：

1. FileSpec 标注破解状态；
2. 保留 unknown 字段；
3. 增加样本覆盖；
4. 通过 warning 暴露异常；
5. 使用 ADR 记录重大格式变化。

---

### 11.2 路径识别误判

风险：

- 用户父目录下存在多个通达信目录；
- 自动搜索可能找到非预期目录。

应对：

1. 多候选时报错；
2. 自动修正时发出 warning；
3. 提供 `strict=True`；
4. 提供 `auto_locate=False`；
5. 提供诊断工具。

---

### 11.3 复权计算复杂

风险：

- 复权涉及除权除息、股本变化、分红送转等；
- 不同品种可能有差异。

应对：

1. 复权逻辑独立于 parser；
2. 保留原始 corporate action；
3. 增加样本测试；
4. 明确字段单位；
5. 输出复权因子供验证。

---

### 11.4 可选依赖膨胀

风险：

- pandas、polars、arrow、duckdb 等依赖过多。

应对：

1. 核心包不强制依赖；
2. 使用 extras；
3. 导出层延迟 import；
4. 文档说明安装方式。

---

## 12. 版本规划建议

### 12.1 v0.1

目标：

- 文档和架构确立；
- 核心类型初步实现；
- 根目录识别实现；
- TNF、DAY、needini 初步解析。

---

### 12.2 v0.2

目标：

- 高层 `TdxLocal` API；
- securities；
- marketdata.daily；
- calendar；
- 基础测试体系。

---

### 12.3 v0.3

目标：

- base.dbf；
- block；
- minute；
- gbbq；
- actions；
- pandas 导出。

---

### 12.4 v0.4

目标：

- 复权行情；
- 批量读取；
- 性能优化；
- 更多真实样本回归测试。

---

### 12.5 v1.0

目标：

- 公开 API 稳定；
- 核心文件格式稳定；
- 文档完整；
- 测试覆盖充分；
- 可用于上层项目长期依赖。

---

## 13. 路线图维护规则

1. 路线图不是承诺，而是规划；
2. 每个版本发布前应更新路线图状态；
3. 如果优先级发生重大变化，应记录原因；
4. 影响架构的路线调整应新增 ADR；
5. 新增文件格式应同步更新 `file-format-specs/`；
6. 新增公开 API 应同步更新 `api-design.md`；
7. 新增测试策略应同步更新 `testing-strategy.md`。
