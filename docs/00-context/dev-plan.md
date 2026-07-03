# TDXLocalKit 可执行开发计划

> 本文档将 `roadmap.md` 中的阶段性路线图细化为可执行开发计划。  
> `roadmap.md` 负责长期方向；本文档负责实际开发顺序、阶段任务、交付物和验收标准。

---

## 1. 开发计划原则

TDXLocalKit 的开发应遵循：

1. 先工程骨架，后业务功能；
2. 先核心抽象，后具体 parser；
3. 先单文件解析，后跨文件服务；
4. 先 records / dataclass，后 DataFrame 导出；
5. 先正确性，后性能优化；
6. 先最小可用，后批量读取；
7. 先文档和测试同步，后功能扩展；
8. 重大设计变化先 ADR，后代码实现。

---

## 2. 总体开发顺序

推荐开发顺序：

```text
Phase 0.5  工程初始化与文档补全
Phase 1.1  核心类型与错误体系
Phase 1.2  TDX 根目录识别
Phase 1.3  Reader 与通用格式工具
Phase 1.4  TNF 证券档案 parser
Phase 1.5  DAY 日线 parser
Phase 1.6  needini 交易日历 parser 与服务
Phase 1.7  TdxLocal 最小入口
Phase 2.1  Repository 基础规范
Phase 2.2  Securities 高层 API
Phase 2.3  MarketData 高层 API
Phase 2.4  Calendar 高层 API
Phase 2.5  block/fundamental/minute/actions 基础 parser
Phase 3.1  导出层
Phase 3.2  gbbq 与复权
Phase 3.3  批量读取
Phase 4    缓存、存储与性能优化
Phase 5    CLI、插件、更多文件格式和生态工具
```

---

## 3. Phase 0.5：工程初始化与文档补全

### 3.1 目标

在正式编码前补齐长期项目所需的工程基础和跟踪文档。

### 3.2 任务

```text
1. 新增 project-status.md
2. 新增 dev-plan.md
3. 新增 task-board.md
4. 新增 ai-handoff.md
5. 新增 implementation-notes.md
6. 新增 known-issues.md
7. 新增 repository-design.md
8. 新增 export-design.md
9. 新增 logging-design.md
10. 新增 strict-mode.md
11. 新增 schema-policy.md
12. 新增 fixture-policy.md
13. 新增 compatibility.md
14. 新增 release-process.md
15. 新增 performance-baseline.md
16. 新增 api-stability-policy.md
17. 新增 ci.md
18. 后续初始化 pyproject.toml
19. 后续创建基础包结构
20. 后续配置 pytest / ruff / mypy
```

### 3.3 交付物

当前实际文档目录已按用途分组，Phase 0.5 的主要交付物包括：

```text
docs/00-context/project-status.md
docs/00-context/dev-plan.md
docs/00-context/task-board.md
docs/00-context/ai-handoff.md
docs/00-context/implementation-notes.md
docs/00-context/known-issues.md
docs/00-context/session-log.md
docs/01-architecture/repository-design.md
docs/01-architecture/export-design.md
docs/01-architecture/logging-design.md
docs/01-architecture/strict-mode.md
docs/01-architecture/schema-policy.md
docs/01-architecture/compatibility.md
docs/02-development/release-process.md
docs/02-development/api-stability-policy.md
docs/02-development/ci.md
docs/05-testing/fixture-policy.md
docs/05-testing/performance-baseline.md
docs/06-sessions/2026-07-02-phase-0.5-doc-system.md
```

### 3.4 退出标准

```text
[x] 所有新增上下文文档已经创建
[x] task-board.md 中已有 Phase 1.1 任务
[x] ai-handoff.md 能支持 AI 上下文恢复
[x] project-status.md 能反映当前项目状态
[x] implementation-notes.md 已记录文档机制建立
[x] known-issues.md 已记录待确认事项
[x] session-log.md 已建立历史会话索引
[x] Phase 0.5 历史 session 已补全
```

说明：

Phase 0.5 已完成。当前项目已进入 Phase 1.2 准备阶段。

---

## 4. Phase 1.1：核心类型与错误体系

### 4.1 目标

实现 SDK 的最小核心抽象，为后续 parser、repository、client 提供统一基础。

### 4.2 开发顺序

```text
1. tdxlocalkit/core/errors.py
2. tdxlocalkit/core/confidence.py
3. tdxlocalkit/core/filespec.py
4. tdxlocalkit/core/result.py
5. tdxlocalkit/core/parser.py
6. tdxlocalkit/core/registry.py
7. tdxlocalkit/domain/common/market.py
8. tdxlocalkit/domain/common/security_id.py
```

### 4.3 必须实现

#### 错误体系

```python
TdxError
TdxRootError
TdxRootNotFoundError
TdxRootAmbiguousError
TdxFileNotFoundError
TdxFileFormatError
TdxDecodeError
TdxValidationError
TdxUnsupportedFormatError
TdxCryptoError
TdxWarning
TdxRootWarning
```

#### 核心枚举

```python
CrackStatus
FieldConfidence
FileFormat
ApiStability
```

#### 核心模型

```python
FileSpec
ParseWarning
ParseError
ParseResult
Parser
Registry
```

#### 通用领域模型

```python
Market
SecurityId
```

### 4.4 测试要求

```text
tests/unit/core/test_errors.py
tests/unit/core/test_filespec.py
tests/unit/core/test_result.py
tests/unit/domain/common/test_market.py
tests/unit/domain/common/test_security_id.py
```

### 4.5 退出标准

```text
[x] 所有错误类型已实现
[x] Market 支持 from_id/from_prefix/from_tnf_file
[x] SecurityId 支持全部约定输入格式
[x] SecurityId 拒绝单独 6 位代码
[x] FileSpec 可描述文件格式
[x] FileSpec 校验 relative_paths 必须为相对路径
[x] ParseResult 可携带 records、metadata、warnings、errors
[x] Parser 抽象已实现
[x] FileSpecRegistry 已实现
[x] 核心包不依赖 pandas
[x] 核心类型单元测试文件已创建
[?] 本地 pytest 实际运行结果需用户确认
```

说明：

根据当前任务看板，Phase 1.1 已标记为完成；但当前合并上下文未提供本地终端运行输出，因此 pytest 实际运行结果仍建议用户确认。

---

## 5. Phase 1.2：TDX 根目录识别

### 5.1 目标

实现 TDX 根目录自动识别、路径规范化、路径诊断和错误提示。

### 5.2 开发文件

```text
tdxlocalkit/io/path_resolver.py
tdxlocalkit/io/filesystem.py
```

### 5.3 实现对象

```python
TdxRootCandidate
TdxRootLocator
TdxRootDiagnostic
```

### 5.4 行为

```text
1. 规范化路径
2. 检查当前路径是否为根目录
3. 向上搜索最多 4 级
4. 向下搜索直接子目录 1 层
5. 唯一候选自动修正并 warning
6. 多候选抛 TdxRootAmbiguousError
7. 无候选抛 TdxRootNotFoundError
8. strict=True 时不自动修正
```

### 5.5 退出标准

```text
[ ] 正确根目录可识别
[ ] 子目录可向上修正
[ ] 父目录可向下搜索
[ ] 多候选时报错
[ ] 无效路径报诊断错误
[ ] 自动修正发 TdxRootWarning
[ ] 不依赖根目录名称
```

---

## 6. Phase 1.3：Reader 与格式工具

### 6.1 目标

实现 parser 所需的底层读取工具和格式校验工具。

### 6.2 开发文件

```text
tdxlocalkit/io/binary_reader.py
tdxlocalkit/io/text_reader.py
tdxlocalkit/io/encoding.py
tdxlocalkit/formats/fixed_binary.py
tdxlocalkit/formats/ini_like.py
tdxlocalkit/formats/kline_binary.py
```

### 6.3 初期能力

```python
read_bytes(path)
get_file_size(path)
ensure_file_exists(path)
iter_fixed_records(path, header_size, record_size)
read_text_with_fallback(path, encodings)
validate_fixed_record_file(file_size, header_size, record_size)
```

### 6.4 暂不实现

```text
1. 完整 mmap
2. 完整 DBF reader
3. 加密 reader
4. 复杂缓存
```

---

## 7. Phase 1.4：TNF 证券档案 parser

### 7.1 目标

实现第一批基础 parser，用于证券基础档案解析。

### 7.2 开发文件

```text
tdxlocalkit/domain/security/models.py
tdxlocalkit/domain/security/enums.py
tdxlocalkit/domain/security/spec.py
tdxlocalkit/domain/security/tnf.py
tdxlocalkit/domain/security/classifier.py
```

### 7.3 初版能力

```text
1. 解析 shs.tnf / szs.tnf / bjs.tnf
2. 文件头 50 字节
3. 记录长度 360 字节
4. 根据文件名识别市场
5. 解析 code
6. 解析 name
7. 构造 SecurityId
8. 保留 header、raw、unknown
9. 返回 ParseResult
```

### 7.4 退出标准

```text
[ ] TNF 文件大小校验通过
[ ] code/name 可解析
[ ] SecurityId 构造正确
[ ] unknown 字段保留
[ ] 异常文件有明确错误或 warning
```

---

## 8. Phase 1.5：DAY 日线 parser

### 8.1 目标

实现单证券日线行情解析。

### 8.2 开发文件

```text
tdxlocalkit/domain/marketdata/models.py
tdxlocalkit/domain/marketdata/enums.py
tdxlocalkit/domain/marketdata/spec.py
tdxlocalkit/domain/marketdata/day.py
tdxlocalkit/domain/marketdata/coefficient.py
```

### 8.3 初版能力

```text
1. 解析 .day 文件
2. 每条记录 32 字节
3. 解析日期
4. 价格除以 100
5. 解析 amount
6. 解析 volume
7. 保留 unknown_8
8. 支持 read_last
9. 支持 read_range
```

---

## 9. Phase 1.6：needini 日历 parser 与服务

### 9.1 目标

实现节假日解析和基础交易日判断。

### 9.2 开发文件

```text
tdxlocalkit/domain/calendar/models.py
tdxlocalkit/domain/calendar/spec.py
tdxlocalkit/domain/calendar/needini.py
tdxlocalkit/domain/calendar/service.py
```

### 9.3 初版能力

```text
1. 解析年份 section
2. 解析 NUM
3. 解析 Y1/Y2 等节假日
4. 判断周末
5. 判断节假日
6. 判断交易日
7. 计算前后交易日
```

---

## 10. Phase 1.7：TdxLocal 最小入口

### 10.1 目标

提供用户可用的最小高层入口。

### 10.2 开发文件

```text
tdxlocalkit/client/context.py
tdxlocalkit/client/local.py
tdxlocalkit/client/facade.py
tdxlocalkit/__init__.py
```

### 10.3 初版 API

```python
from tdxlocalkit import TdxLocal

tdx = TdxLocal("D:/your_tdx_path")

tdx.securities.all()
tdx.securities.by_market("sh")
tdx.securities.get("sh.600519")

tdx.marketdata.daily("sh.600519")
tdx.marketdata.daily("sh", "600519")

tdx.calendar.is_trading_day("2026-02-06")
```

---

## 11. Phase 2：高层 API 与更多 parser

### 11.1 目标

在基础 parser 之上构建 Repository 和领域服务。

### 11.2 推荐顺序

```text
1. Repository 基础规范
2. Securities API
3. MarketData daily API
4. Calendar API
5. tdxzs3.cfg parser
6. infoharbor_block.dat parser
7. base.dbf parser
8. minute parser
9. gbbq.map parser
10. gbbq parser
11. actions API
```

---

## 12. Phase 3：导出、复权、批量读取

### 12.1 推荐顺序

```text
1. JSON 导出
2. pandas 导出
3. polars 导出
4. arrow 导出
5. corporate actions repository
6. 复权因子计算
7. daily_adjusted API
8. daily_many
9. daily_by_market
10. daily_all
```

---

## 13. Phase 4：缓存、存储与性能优化

### 13.1 推荐顺序

```text
1. 内存缓存
2. 证券档案缓存
3. 交易日历缓存
4. 文件 metadata 缓存
5. read_last 优化
6. read_range 优化
7. mmap
8. SQLite / DuckDB / Parquet 可选存储
```

---

## 14. Phase 5：生态工具

### 14.1 候选能力

```text
1. CLI diagnose
2. CLI list-securities
3. CLI inspect-file
4. CLI export-day
5. 文档站
6. 插件机制
7. 更多通达信文件格式
```

---

## 15. 每阶段开发完成定义

每个阶段完成必须满足：

```text
[ ] 代码实现完成
[ ] 单元测试完成
[ ] 集成测试必要部分完成
[ ] 文档同步更新
[ ] task-board.md 状态更新
[ ] project-status.md 状态更新
[ ] implementation-notes.md 记录关键实现
[ ] 如有重大决策，新增 ADR
```
