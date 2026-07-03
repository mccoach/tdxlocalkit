# TDXLocalKit 技术架构设计与开发规范

> 通达信本地数据解析 SDK 的长期技术基准文档
> 本文档用于指导 TDXLocalKit 的目录设计、模块边界、核心抽象、开发规则、扩展方式与长期演进。

---

## 1. 文档信息

| 项目 | 内容 |
|---|---|
| 文档名称 | TDXLocalKit 技术架构设计与开发规范 |
| 文档版本 | v0.1 |
| 项目名称 | TDXLocalKit |
| 项目定位 | 通达信本地数据解析与访问 SDK |
| 当前状态 | 草案 |
| 创建目的 | 作为后续长期开发、重构、扩展、测试和文档维护的技术依据 |
| 维护方式 | 随项目演进持续修订，重大架构决策需补充 ADR |

---

## 2. 项目背景

通达信客户端会在本地保存大量证券市场相关数据文件，包括但不限于：

- 证券基础档案；
- 行情快照；
- 日线行情；
- 分钟线行情；
- 板块定义；
- 板块成分；
- 财务基本面；
- 股本变迁；
- 除权除息；
- 节假日休市日历；
- 行业分类；
- 地域分类；
- 其他缓存、索引、配置和扩展文件。

这些文件存在多种格式：

- 二进制定长记录；
- 文本文件；
- DBF 文件；
- 加密二进制文件；
- 索引文件；
- INI 风格文件；
- 滚动窗口行情文件；
- 未来未知格式文件。

如果每个上层软件都单独实现这些解析逻辑，会导致：

- 重复开发；
- 解析规则不一致；
- 字段含义难以统一；
- 后续维护困难；
- 扩展成本高；
- 数据质量不可控。

因此，TDXLocalKit 的目标是构建一个长期可维护、可扩展、可复用的通达信本地数据解析与访问 SDK。

---

## 3. 项目定位

TDXLocalKit 不是一次性脚本集合，而是面向长期开发的底层通用包。

### 3.1 项目目标

TDXLocalKit 旨在提供：

1. 通达信本地文件的稳定解析能力；
2. 标准化的数据模型；
3. 统一的市场、证券、板块、行情、财务、复权等领域抽象；
4. 可扩展的文件格式管理机制；
5. 可选的数据导出能力；
6. 面向上层应用的统一访问入口；
7. 对未来未知文件的扩展空间；
8. 对已破解、部分破解、未知字段的规范化管理。

### 3.2 项目非目标

第一阶段不以以下内容为目标：

1. 不负责联网下载行情；
2. 不负责交易接口；
3. 不负责实时行情推送；
4. 不强制依赖 pandas；
5. 不强制构建数据库；
6. 不以图形界面为核心目标；
7. 不保证所有通达信文件在第一阶段全部支持；
8. 不在 parser 层做过重业务推断。

---

## 4. 核心设计原则

TDXLocalKit 的长期开发应遵守以下原则。

### 4.1 领域优先，而不是文件优先

项目不采用单一 `parsers/` 目录堆叠所有文件解析器。

文件解析器应归属于对应业务领域：

| 领域 | 示例文件 |
|---|---|
| security | `shs.tnf` / `szs.tnf` / `bjs.tnf` |
| fundamental | `base.dbf` |
| block | `infoharbor_block.dat` / `tdxzs3.cfg` |
| calendar | `needini.dat` |
| corporate_action | `gbbq` / `gbbq.map` |
| marketdata | `*.day` / `*.lc1` / `*.lc5` |

---

### 4.2 底层解析与业务解释分离

Parser 只负责把文件结构正确读出来。

业务解释、字段推断、证券类型判断、复权计算、关联查询等逻辑应放在对应的：

- classifier；
- interpreter；
- service；
- repository；
- adjust engine；
- relation helper。

例如：

- `tnf.py` 解析 `type_val`；
- `classifier.py` 根据市场、代码前缀、`type_val` 推断证券类型；
- `gbbq.py` 解包原始记录；
- `adjust.py` 根据 category=1 的除权除息记录计算复权因子。

---

### 4.3 未知字段不得丢弃

对于尚未破解或含义存疑字段，必须保留。

例如：

- `tnf` 的未定字段 A；
- `tnf` 的未定字段 B；
- `tnf` 的未知文件头；
- `base.dbf` 中存疑的 `GJG`、`ZGG`；
- `.day` 第 8 字段；
- 未来未知文件中的保留字段。

推荐放入：

```python
raw: dict
unknown: dict
reserved: dict
```

不得因为当前业务暂时不用而丢弃原始信息。

---

### 4.4 核心解析层不得强制依赖 pandas

pandas、polars、pyarrow 等数据分析库应作为可选依赖。

Parser 默认应返回：

- dataclass；
- list；
- iterator；
- ParseResult；
- generator；
- 或项目内部标准结构。

DataFrame 转换应放在 `export/` 层。

---

### 4.5 所有文件格式必须有 FileSpec

每种支持的文件都应建立对应 FileSpec，用于记录：

- 文件名称；
- 相对路径；
- 所属领域；
- 文件格式；
- 字符编码；
- 字节序；
- 文件头大小；
- 记录大小；
- 破解状态；
- 字段可信度；
- 校验规则；
- 关联文件。

---

### 4.6 所有跨文件关联必须通过标准化 SecurityId

证券唯一标识不得只使用 6 位代码。

内部对象形式统一使用：

```python
SecurityId(market=Market.SH, code="600519")
```

其中 `Market.SH` 是 `Market` 枚举的成员，表示上交所市场。

TDXLocalKit 的标准字符串形式采用：

```text
sh.600519
sz.000001
bj.920001
```

规则：

- 市场前缀使用小写，与通达信文件目录前缀一致；
- 市场与代码之间以 `.` 分隔；
- 代码为 6 位数字；
- 该格式便于未来扩展至其他市场或数据源，分隔符使市场与代码边界清晰。

TDX 文件 stem 形式（用于文件路径拼接）：

```text
sh600519    →    sh600519.day / sh600519.lc1 / sh600519.lc5
```

对外输入应兼容以下形式，内部统一归一化：

```text
sh.600519
sh600519
SH600519
600519.sh
600519.SH
```

---

### 4.7 解析正确性优先于便利性

TDXLocalKit 首先是底层数据解析包，数据正确性优先于 API 简便性。

上层便利 API 可以提供，但不能牺牲：

- 原始字段完整性；
- 单位准确性；
- 类型准确性；
- 字段可信度标记；
- 错误与警告信息。

---

### 4.8 可扩展优先

新增文件解析器时应遵守现有架构，不应破坏既有模块边界。

未来可以扩展：

- `tdxhy.cfg`；
- `tdxchain.cfg`；
- `tdxzsbase.cfg`；
- `tdxzsbase2.cfg`；
- `infoharbor_ex.code`；
- `infoharbor_ex.name`；
- `.tcu`；
- `cw` 财务目录；
- 其他通达信本地文件。

---

## 5. 术语表

| 术语 | 含义 |
|---|---|
| TDX | 通达信 |
| TDXLocalKit | 本项目名称 |
| TDX 根目录 | 通达信安装目录，即包含 `T0002/hq_cache/` 和 `vipdoc/` 两个子目录的目录。根目录名称由用户安装时自定义，不固定，TDXLocalKit 通过子目录结构特征识别，而非依赖目录名称。 |
| Market | 市场，统一表示沪、深、北 |
| SecurityId | 证券唯一标识，由 market + code 组成，标准字符串形式为 `sh.600519` |
| Parser | 文件结构解析器 |
| Reader | 底层字节或文本读取工具 |
| Format | 通用文件格式抽象 |
| Domain | 业务领域模块 |
| Repository | 面向某个领域的数据访问对象 |
| Service | 跨文件、跨领域或包含业务规则的服务对象 |
| FileSpec | 文件格式元数据定义 |
| ParseResult | 解析结果标准结构 |
| Raw Record | 原始解析记录 |
| Domain Model | 领域模型 |
| CrackStatus | 文件破解状态 |
| FieldConfidence | 字段可信度 |
| ADR | Architecture Decision Record，架构决策记录 |

---

## 6. 总体架构

TDXLocalKit 采用：

> 领域分层架构 + 轻量 FileSpec 注册机制 + 可选导出适配

整体分层如下：

```text
┌──────────────────────────────┐
│        上层业务软件            │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│       client / TdxLocal       │
│     对外统一入口与门面层        │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│            domain             │
│ security / marketdata / ...   │
│       领域模型与领域服务        │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│           formats             │
│ fixed binary / text / dbf ... │
│       通用文件格式抽象          │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│              io               │
│ binary / text / dbf / mmap    │
│   底层文件读取与路径识别能力    │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│        通达信本地文件系统       │
└──────────────────────────────┘
```

---

## 7. 推荐项目目录结构

```text
tdxlocalkit/
├── __init__.py
├── py.typed
├── core/
│   ├── __init__.py
│   ├── enums.py
│   ├── errors.py
│   ├── types.py
│   ├── parser.py
│   ├── filespec.py
│   ├── registry.py
│   ├── result.py
│   └── confidence.py
├── io/
│   ├── __init__.py
│   ├── filesystem.py
│   ├── path_resolver.py      # TdxRootLocator / TdxRootDiagnostic / TdxRootCandidate
│   ├── binary_reader.py
│   ├── text_reader.py
│   ├── dbf_reader.py
│   ├── mmap_reader.py
│   └── encoding.py
├── formats/
│   ├── __init__.py
│   ├── fixed_binary.py
│   ├── encrypted_fixed_binary.py
│   ├── delimited_text.py
│   ├── ini_like.py
│   ├── dbf.py
│   └── kline_binary.py
├── domain/
│   ├── __init__.py
│   ├── common/
│   │   ├── __init__.py
│   │   ├── market.py
│   │   ├── security_id.py
│   │   └── date.py
│   ├── security/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── enums.py
│   │   ├── tnf.py
│   │   ├── classifier.py
│   │   ├── repository.py
│   │   └── spec.py
│   ├── fundamental/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── fields.py
│   │   ├── base_dbf.py
│   │   ├── repository.py
│   │   └── spec.py
│   ├── block/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── enums.py
│   │   ├── infoharbor_block.py
│   │   ├── tdxzs3.py
│   │   ├── hierarchy.py
│   │   ├── repository.py
│   │   └── spec.py
│   ├── calendar/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── needini.py
│   │   ├── service.py
│   │   └── spec.py
│   ├── corporate_action/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── enums.py
│   │   ├── gbbq.py
│   │   ├── gbbq_map.py
│   │   ├── adjust.py
│   │   ├── capital_chain.py
│   │   ├── repository.py
│   │   └── spec.py
│   └── marketdata/
│       ├── __init__.py
│       ├── models.py
│       ├── enums.py
│       ├── coefficient.py
│       ├── day.py
│       ├── minute.py
│       ├── ext_field.py
│       ├── repository.py
│       └── spec.py
├── crypto/
│   ├── __init__.py
│   ├── blowfish.py
│   ├── keys.py
│   └── checksum.py
├── client/
│   ├── __init__.py
│   ├── local.py
│   ├── context.py
│   └── facade.py
├── export/
│   ├── __init__.py
│   ├── pandas.py
│   ├── polars.py
│   ├── arrow.py
│   └── json.py
├── storage/
│   ├── __init__.py
│   ├── memory.py
│   ├── sqlite.py
│   ├── duckdb.py
│   └── parquet.py
├── utils/
│   ├── __init__.py
│   ├── datetime.py
│   ├── validation.py
│   ├── numeric.py
│   └── cache.py
└── tests/
    ├── unit/
    ├── integration/
    └── fixtures/
```

---

## 8. 模块职责

### 8.1 `core/`

核心抽象层。

负责：

- 通用枚举；
- 基础错误类型；
- Parser 抽象；
- ParseResult；
- FileSpec；
- Registry；
- 破解状态；
- 字段可信度；
- 项目内部通用类型。

不得依赖具体业务领域模块。

---

### 8.2 `io/`

底层文件读取层。

负责：

- TDX 根目录定位与验证（`TdxRootLocator`）；
- 根目录诊断报告（`TdxRootDiagnostic`）；
- 文件路径解析；
- 二进制读取；
- 文本读取；
- DBF 读取封装；
- mmap 读取；
- 编码处理；
- 文件存在性检查；
- 文件大小检查。

不得包含通达信业务规则。

注意：根目录识别逻辑属于 IO 层职责，因为它只涉及文件系统特征检测，不涉及任何业务语义。

---

### 8.3 `formats/`

通用文件格式抽象层。

负责抽象：

- 定长二进制记录；
- 加密定长二进制记录；
- 分隔符文本；
- INI 风格文本；
- DBF；
- K 线二进制结构。

不得直接包含具体业务模型。

---

### 8.4 `domain/`

领域模块层。

负责：

- 具体 TDX 文件解析；
- 领域模型；
- 字段解释；
- 证券分类；
- 板块层级；
- 日历服务；
- 复权计算；
- 高层领域 repository。

---

### 8.5 `crypto/`

加密算法模块。

当前主要用于：

- gbbq Blowfish 解密；
- 密钥表管理；
- 密钥表校验。

不得把加密算法散落在具体 parser 中。

---

### 8.6 `client/`

对外统一入口。

提供：

```python
tdx = TdxLocal(root)
```

并通过该入口访问：

- securities；
- marketdata；
- blocks；
- calendar；
- actions；
- fundamentals。

---

### 8.7 `export/`

数据导出适配层。

负责：

- pandas；
- polars；
- pyarrow；
- JSON；
- CSV 等导出。

核心 parser 不得直接依赖该层。

---

### 8.8 `storage/`

缓存与持久化层。

预留用于：

- memory cache；
- sqlite；
- duckdb；
- parquet；
- arrow dataset。

第一阶段可以先不完整实现。

---

### 8.9 `utils/`

通用工具层。

负责：

- 日期处理；
- 数值处理；
- 校验工具；
- 缓存辅助；
- 编码辅助。

应尽量减少对业务模块的依赖。

---

## 9. 模块依赖规则

允许依赖方向：

```text
core       -> 无业务依赖
utils      -> core 或无依赖
io         -> core / utils
formats    -> core / io / utils
crypto     -> core / utils
domain     -> core / io / formats / crypto / utils
client     -> domain / core / io
export     -> domain / core / 可选第三方库
storage    -> domain / core / 可选数据库库
```

禁止依赖方向：

```text
core -> domain
core -> client
io -> domain
formats -> domain
domain -> client
domain -> export
domain -> storage
parser -> pandas
parser -> polars
parser -> pyarrow
```

---

## 10. 核心抽象

### 10.1 Parser

Parser 是文件结构解析器。

建议接口：

```python
class Parser:
    def parse(self, source, **kwargs):
        raise NotImplementedError
```

Parser 只负责解析，不负责复杂跨文件业务。

---

### 10.2 ParseResult

标准解析结果。

建议结构：

```python
@dataclass
class ParseResult:
    records: list
    metadata: dict
    warnings: list
    errors: list
    source: str | None = None
    spec: FileSpec | None = None
    elapsed_ms: float | None = None
```

---

### 10.3 FileSpec

每种文件必须有 FileSpec。

建议结构：

```python
@dataclass(frozen=True)
class FileSpec:
    name: str
    domain: str
    format: str
    relative_paths: tuple[str, ...]
    status: CrackStatus
    encoding: str | None = None
    endian: str | None = None
    header_size: int | None = None
    record_size: int | None = None
    description: str | None = None
    related_files: tuple[str, ...] = ()
```

注意：`relative_paths` 中的路径均为相对于 TDX 根目录的相对路径，与根目录名称无关。

---

### 10.4 Registry

Registry 用于集中登记支持的文件格式和 parser。

第一阶段采用轻量机制，不做复杂插件系统。

用途：

- 查询当前支持哪些文件；
- 自动生成文档；
- 统一校验文件；
- 管理破解状态；
- 未来扩展插件。

---

### 10.5 SecurityId

证券唯一标识。

```python
@dataclass(frozen=True)
class SecurityId:
    market: Market
    code: str
```

**标准字符串形式：**

```text
sh.600519
sz.000001
bj.920001
```

规则：

- 市场前缀使用小写，与通达信文件目录前缀一致；
- 市场与代码之间以 `.` 分隔；
- 代码为 6 位数字；
- 该格式便于未来扩展至其他市场或数据源，分隔符使市场与代码边界清晰。

**TDX 文件 stem 形式（用于路径拼接）：**

```text
sh600519    →    sh600519.day / sh600519.lc1 / sh600519.lc5
```

**应提供的方法：**

```python
sid.standard        # "sh.600519"
sid.tdx_stem        # "sh600519"
sid.filename(ext)   # "sh600519.day"
str(sid)            # "sh.600519"

SecurityId.from_string("sh.600519")
SecurityId.from_string("sh600519")
SecurityId.from_string("SH600519")
SecurityId.from_string("600519.sh")
```

**对外输入兼容格式：**

| 输入格式 | 示例 |
|---|---|
| 标准形式 | `sh.600519` |
| 无分隔符小写 | `sh600519` |
| 无分隔符大写 | `SH600519` |
| 后缀形式小写 | `600519.sh` |
| 后缀形式大写 | `600519.SH` |

---

## 11. 市场模型

统一市场枚举：

```python
class Market(Enum):
    SZ = 0
    SH = 1
    BJ = 2
```

映射关系：

| Market | 数字编号 | 前缀 | tnf 文件 | SecurityId 前缀 |
|---|---:|---|---|---|
| SZ | 0 | `sz` | `szs.tnf` | `sz` |
| SH | 1 | `sh` | `shs.tnf` | `sh` |
| BJ | 2 | `bj` | `bjs.tnf` | `bj` |

应提供转换能力：

```python
Market.from_id(0)
Market.from_prefix("sz")
Market.from_tnf_file("szs.tnf")
market.id
market.prefix      # "sz" / "sh" / "bj"
market.tnf_file    # "szs.tnf" / "shs.tnf" / "bjs.tnf"
```

注意：SecurityId 的字符串形式中市场前缀与 `market.prefix` 一致，均为小写两字母。

---

## 12. 领域模块设计

### 12.1 `domain/common/`

存放跨领域通用模型：

- `Market`
- `SecurityId`
- 日期工具
- 市场转换
- 代码标准化

---

### 12.2 `domain/security/`

负责：

- 证券基础档案；
- `tnf` 文件解析；
- 证券类型推断；
- 证券名称、代码、拼音、昨收价读取。

当前支持文件：

- `shs.tnf`
- `szs.tnf`
- `bjs.tnf`

---

### 12.3 `domain/fundamental/`

负责：

- 基本面快照；
- 股本结构；
- 财务摘要；
- 地域、行业粗分类字段。

当前支持文件：

- `base.dbf`

---

### 12.4 `domain/block/`

负责：

- 板块定义；
- 板块成分；
- 行业层级；
- 概念；
- 风格；
- 地域；
- 指数成分。

当前支持文件：

- `infoharbor_block.dat`
- `tdxzs3.cfg`

未来支持：

- `tdxhy.cfg`
- `tdxchain.cfg`
- `tdxzsbase.cfg`
- `tdxzsbase2.cfg`
- `infoharbor_ex.code`
- `infoharbor_ex.name`

---

### 12.5 `domain/calendar/`

负责：

- 节假日解析；
- 周末排除；
- 交易日判断；
- 前后交易日计算；
- 交易日序列生成。

当前支持文件：

- `needini.dat`

---

### 12.6 `domain/corporate_action/`

负责：

- 除权除息；
- 股本变迁；
- 增发；
- 解禁；
- 股改；
- 可转债转股价；
- 复权因子计算。

当前支持文件：

- `gbbq`
- `gbbq.map`

---

### 12.7 `domain/marketdata/`

负责：

- 日线行情；
- 1 分钟线；
- 5 分钟线；
- 价格系数；
- 成交量系数；
- 扩展字段解释。

当前支持文件：

- `*.day`
- `*.lc1`
- `*.lc5`

---

## 13. 文件与模块映射表

| 文件 | 模块 |
|---|---|
| `shs.tnf` / `szs.tnf` / `bjs.tnf` | `domain/security/tnf.py` |
| `base.dbf` | `domain/fundamental/base_dbf.py` |
| `infoharbor_block.dat` | `domain/block/infoharbor_block.py` |
| `tdxzs3.cfg` | `domain/block/tdxzs3.py` |
| `needini.dat` | `domain/calendar/needini.py` |
| `gbbq` | `domain/corporate_action/gbbq.py` |
| `gbbq.map` | `domain/corporate_action/gbbq_map.py` |
| `*.day` | `domain/marketdata/day.py` |
| `*.lc1` / `*.lc5` | `domain/marketdata/minute.py` |
| Blowfish | `crypto/blowfish.py` |
| 密钥表 | `crypto/keys.py` |

---

## 14. 破解状态与字段可信度

### 14.1 CrackStatus

```python
class CrackStatus(Enum):
    FULL = "full"
    PARTIAL = "partial"
    UNKNOWN = "unknown"
    EXPERIMENTAL = "experimental"
```

含义：

| 状态 | 含义 |
|---|---|
| FULL | 完全破解，核心字段含义确认 |
| PARTIAL | 部分破解，存在未知字段或存疑字段 |
| UNKNOWN | 未破解 |
| EXPERIMENTAL | 实验性支持，不保证稳定 |

---

### 14.2 FieldConfidence

```python
class FieldConfidence(Enum):
    CONFIRMED = "confirmed"
    INFERRED = "inferred"
    UNKNOWN = "unknown"
    RESERVED = "reserved"
```

含义：

| 状态 | 含义 |
|---|---|
| CONFIRMED | 已确认 |
| INFERRED | 推测但较可信 |
| UNKNOWN | 未知 |
| RESERVED | 保留字段 |

---

## 15. 错误与警告体系

### 15.1 异常类型

建议定义：

```python
class TdxError(Exception): ...

# 根目录相关
class TdxRootError(TdxError): ...
class TdxRootNotFoundError(TdxRootError): ...
class TdxRootAmbiguousError(TdxRootError): ...

# 文件相关
class TdxFileNotFoundError(TdxError): ...
class TdxFileFormatError(TdxError): ...
class TdxDecodeError(TdxError): ...
class TdxValidationError(TdxError): ...
class TdxUnsupportedFormatError(TdxError): ...
class TdxCryptoError(TdxError): ...
```

### 15.2 警告类型

```python
class TdxWarning(UserWarning): ...
class TdxRootWarning(TdxWarning): ...  # 根目录自动修正时发出
```

---

### 15.3 ParseWarning

非致命问题使用 warning。

```python
@dataclass
class ParseWarning:
    code: str
    message: str
    context: dict | None = None
```

常见 warning：

| code | 含义 |
|---|---|
| FILE_SIZE_NOT_ALIGNED | 文件大小不能被记录长度整除 |
| UNKNOWN_FIELD_NONZERO | 未知字段出现非零值 |
| RECORD_COUNT_MISMATCH | 头部记录数与实际记录数不一致 |
| ENCODING_FALLBACK | 编码回退 |
| UNSUPPORTED_VALUE | 出现未知枚举值 |
| PARTIAL_CRACK_FIELD | 字段含义存疑 |

---

## 16. 文件校验规则

| 文件 | 校验规则 |
|---|---|
| `tnf` | `(file_size - 50) % 360 == 0` |
| `base.dbf` | DBF 头部记录数与实际记录数一致 |
| `infoharbor_block.dat` | 头部成分股数量与实际成员数量一致 |
| `tdxzs3.cfg` | 每行固定 6 个字段 |
| `needini.dat` | `NUM` 与 `Y` 行数量一致 |
| `gbbq` | `file_size == 4 + count * 29` |
| `gbbq.map` | 有效记录格式为 `CCCCCCDDDD` |
| `*.day` | `file_size % 32 == 0` |
| `*.lc1` / `*.lc5` | `file_size % 32 == 0` |

---

## 17. 数据导出策略

Parser 默认不返回 DataFrame。

建议：

```python
result = parser.parse(path)
records = result.records
```

DataFrame 转换通过：

```python
result.to_pandas()
result.to_polars()
```

或：

```python
from tdxlocalkit.export import to_pandas
df = to_pandas(records)
```

可选依赖建议：

```text
tdxlocalkit[pandas]
tdxlocalkit[polars]
tdxlocalkit[arrow]
tdxlocalkit[all]
```

---

## 18. 对外 API 总体形态

统一入口：

```python
from tdxlocalkit import TdxLocal

tdx = TdxLocal("D:/your_tdx_path")
```

注意：通达信安装目录名由用户自定义，不固定为某个特定名称。
`TdxLocal` 接受任意路径，内部通过 `TdxRootLocator` 识别有效根目录。

示例：

```python
tdx.securities.all()
tdx.securities.get("sh", "600519")

tdx.marketdata.daily("sh", "600519")
tdx.marketdata.minute("sz", "300760", freq="5m")

tdx.blocks.members("880515")
tdx.blocks.of_security("sz", "000001")

tdx.calendar.is_trading_day("2026-02-06")
tdx.calendar.trading_days("2025-01-01", "2025-12-31")

tdx.actions.by_security("sh", "600519")
tdx.marketdata.daily_adjusted("sh", "600519", adjust="qfq")
```

---

## 19. TDX 根目录识别机制

### 19.1 背景

通达信本地数据目录层级较深，用户在初始化 `TdxLocal` 时可能传入错误的路径层级，例如：

- 传入了 `vipdoc` 子目录；
- 传入了 `T0002/hq_cache` 子目录；
- 传入了磁盘根目录或上级目录；
- 路径末尾含空格；
- 使用了反斜杠或相对路径。

TDXLocalKit 应对传入路径具备一定容错能力，而不是直接抛出不明确的文件未找到错误。

---

### 19.2 根目录强特征

通达信根目录名由用户安装时自定义，不固定。
但根目录下的子目录结构是固定的，可作为识别特征。

以下两个子目录必须同时存在，才能确认为有效的 TDX 根目录：

| 特征路径（相对根目录） | 说明 |
|---|---|
| `T0002/hq_cache/` | 行情缓存目录，固定路径 |
| `vipdoc/` | K 线数据目录，固定路径 |

次强特征（存在则提升置信度）：

| 特征路径（相对根目录） | 说明 |
|---|---|
| `T0002/hq_cache/shs.tnf` | 沪市证券档案 |
| `T0002/hq_cache/szs.tnf` | 深市证券档案 |
| `T0002/hq_cache/needini.dat` | 节假日文件 |
| `vipdoc/sh/lday/` | 沪市日线目录 |
| `vipdoc/sz/lday/` | 深市日线目录 |

以上所有路径均为**相对于根目录的路径**，与根目录本身的名称无关。

---

### 19.3 自动修正行为

`TdxLocal` 初始化时，内部通过 `TdxRootLocator` 执行以下流程：

```text
1. 规范化路径（展开 ~、解析相对路径、strip 空格、统一斜杠）
2. 检测当前路径是否满足强特征
3. 如果满足 → 直接使用
4. 如果不满足 → 向上搜索（最多 4 级父目录）
5. 向上找到唯一候选 → 自动使用，发出 TdxRootWarning
6. 向上找到多个候选 → 抛出 TdxRootAmbiguousError，列出所有候选
7. 向上找不到 → 向下搜索直接子目录（仅搜索一层）
8. 向下找到唯一候选 → 自动使用，发出 TdxRootWarning
9. 向下找到多个候选 → 抛出 TdxRootAmbiguousError
10. 完全找不到 → 抛出 TdxRootNotFoundError，附带诊断信息
```

---

### 19.4 错误类型

| 错误类型 | 触发条件 |
|---|---|
| `TdxRootNotFoundError` | 在传入路径及其上下级均找不到有效根目录 |
| `TdxRootAmbiguousError` | 找到多个候选根目录，无法自动决定 |
| `TdxRootWarning` | 传入路径不是根目录，但已自动修正 |

`TdxRootNotFoundError` 应附带诊断信息，说明：

- 当前路径是否存在；
- 强特征是否满足；
- 次强特征满足情况；
- 建议操作。

---

### 19.5 控制参数

`TdxLocal` 提供以下控制参数：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `auto_locate` | `True` | 是否启用自动搜索和修正 |
| `strict` | `False` | 严格模式，路径必须精确，不发 warning，不自动修正 |

示例：

```python
# 默认：自动修正，找不到抛异常
tdx = TdxLocal("D:/your_tdx_path")

# 关闭自动修正
tdx = TdxLocal("D:/your_tdx_path", auto_locate=False)

# 严格模式
tdx = TdxLocal("D:/your_tdx_path", strict=True)
```

---

### 19.6 诊断工具

提供独立诊断工具，用于排查路径问题：

```python
from tdxlocalkit.io import TdxRootDiagnostic

report = TdxRootDiagnostic().diagnose("D:/your_tdx_path")
print(report)
```

输出示例：

```text
路径诊断报告：D:/your_tdx_path
✅ 路径存在
✅ 找到 T0002/hq_cache
✅ 找到 vipdoc
✅ 找到 T0002/hq_cache/shs.tnf
✅ 找到 T0002/hq_cache/szs.tnf
✅ 找到 T0002/hq_cache/needini.dat
✅ 找到 vipdoc/sh/lday
✅ 找到 vipdoc/sz/lday
⚠️  缺少 T0002/hq_cache/gbbq
⚠️  缺少 vipdoc/bj/lday
```

注意：诊断报告中的路径均为相对于根目录的相对路径，根目录名本身不固定。

---

### 19.7 模块位置

根目录识别相关组件放在：

```text
tdxlocalkit/io/path_resolver.py
```

包含：

- `TdxRootLocator`：根目录定位与验证；
- `TdxRootDiagnostic`：诊断报告生成；
- `TdxRootCandidate`：候选结果数据结构。

错误类型定义在：

```text
tdxlocalkit/core/errors.py
```

包含：

- `TdxRootError`（基类）；
- `TdxRootNotFoundError`；
- `TdxRootAmbiguousError`；
- `TdxRootWarning`。

---

### 19.8 当前实现状态

截至 2026-07-03，Phase 1.2 已完成 TDX 根目录识别初版实现。

已实现文件：

```text
tdxlocalkit/io/__init__.py
tdxlocalkit/io/filesystem.py
tdxlocalkit/io/path_resolver.py
tests/unit/io/test_path_resolver.py
```

已实现对象：

```python
normalize_path
TdxRootCandidate
TdxRootDiagnosticReport
TdxRootDiagnostic
TdxRootLocator
```

实际接口包括：

```python
from tdxlocalkit.io import TdxRootLocator

root = TdxRootLocator().locate("D:/your_tdx_path")
root = TdxRootLocator(strict=True).locate("D:/your_tdx_path")
root = TdxRootLocator(auto_locate=False).locate("D:/your_tdx_path")
root = TdxRootLocator().locate("D:/your_tdx_path", strict=True)
root = TdxRootLocator().locate("D:/your_tdx_path", auto_locate=False)
```

当前实现行为：

1. 当前路径同时存在 `T0002/hq_cache/` 和 `vipdoc/` 时，直接识别为 TDX 根目录；
2. 默认模式下，如果当前路径不是根目录，会向上搜索最多 4 级父目录；
3. 默认模式下，如果向上搜索无候选，会向下搜索直接子目录 1 层；
4. 找到唯一候选时自动修正并发出 `TdxRootWarning`；
5. 找到多个候选时抛出 `TdxRootAmbiguousError`，不自动选择；
6. 找不到候选时抛出 `TdxRootNotFoundError`，错误信息包含诊断信息；
7. `strict=True` 时只接受精确根目录，不自动修正；
8. `auto_locate=False` 时只检查当前路径，不自动搜索；
9. 根目录名称不参与判断；
10. 中文路径、随机目录名、不同目录名均已通过单元测试验证。

诊断报告结构：

```python
@dataclass(frozen=True)
class TdxRootDiagnosticReport:
    path: Path
    exists: bool
    is_dir: bool
    required_features: dict[str, bool]
    optional_features: dict[str, bool]
```

诊断报告可用于判断：

```python
report.is_valid_root
report.missing_required_features
report.present_optional_features
report.to_message()
```

本实现严格遵守 ADR-0006。

---

### 19.9 Phase 1.3 Reader 与格式工具实现状态

截至 2026-07-03，Phase 1.3 已完成底层 Reader 与通用格式工具初版实现。

已实现 IO 文件：

```text
tdxlocalkit/io/filesystem.py
tdxlocalkit/io/binary_reader.py
tdxlocalkit/io/encoding.py
tdxlocalkit/io/text_reader.py
tdxlocalkit/io/__init__.py
```

已实现 formats 文件：

```text
tdxlocalkit/formats/__init__.py
tdxlocalkit/formats/fixed_binary.py
tdxlocalkit/formats/ini_like.py
tdxlocalkit/formats/kline_binary.py
```

核心能力：

1. `ensure_file_exists()`：文件存在性与普通文件检查；
2. `get_file_size()`：文件大小读取；
3. `read_bytes()`：完整 bytes 读取；
4. `read_binary_file()`：二进制文件完整读取；
5. `read_bytes_range()`：指定偏移和长度读取；
6. `iter_fixed_records()`：按固定长度迭代二进制记录；
7. `decode_text_with_fallback()`：按编码列表 fallback 解码；
8. `read_text()`：指定编码文本读取；
9. `read_text_with_fallback()`：文本文件 fallback 解码；
10. `FixedRecordLayout`：定长记录布局；
11. `validate_fixed_record_file()`：定长记录文件大小校验；
12. `calculate_fixed_record_count()`：定长记录数量计算；
13. `split_fixed_records()`：bytes 切分为定长记录；
14. `iter_ini_like_lines()`：INI-like 文本行解析；
15. `parse_ini_like_text()`：INI-like 文本解析为嵌套字典；
16. `validate_kline_file_size()`：K 线 32 字节记录文件大小校验；
17. `calculate_kline_record_count()`：K 线记录数量计算。

职责边界：

1. `io/` 只负责文件读取、编码和底层字节访问；
2. `formats/` 只负责通用格式结构校验和切分；
3. 本阶段未实现 TNF、DAY、minute 或 needini parser；
4. 本阶段未引入 pandas、polars、pyarrow；
5. 本阶段未改变根目录识别策略；
6. 本阶段未新增 FileSpec。

本阶段还修正了测试职责边界：

```text
tdxlocalkit/domain/common/test_market.py
tdxlocalkit/domain/common/test_security_id.py
```

已迁移到：

```text
tests/unit/domain/common/test_market.py
tests/unit/domain/common/test_security_id.py
```

源码包目录不再混入 pytest 测试文件。

---

## 20. 性能与内存策略

TDXLocalKit 应支持：

- 全量读取；
- 流式读取；
- iterator；
- mmap；
- `read_last(n)`；
- 按日期范围读取；
- 按证券读取；
- 可选缓存。

Parser 不应默认一次性加载全市场全部分钟线。

---

## 21. 版本与兼容性策略

建议：

- Python 版本：暂定 `Python >= 3.10`，后续可调整；
- 语义化版本号；
- 0.x 阶段允许 API 调整，但必须记录 CHANGELOG；
- 1.0 后公开 API 需要保持兼容；
- 实验性 parser 必须标记 `EXPERIMENTAL`；
- 破坏性变更必须新增 ADR。

---

## 22. 架构演进规则

当出现以下情况时，应新增 ADR：

1. 调整顶层目录结构；
2. 修改 Parser 返回结构；
3. 修改 Market 或 SecurityId 设计；
4. 新增大型领域模块；
5. 引入强依赖；
6. 修改公开 API；
7. 改变未知字段处理策略；
8. 改变缓存或存储方案；
9. 引入插件系统；
10. 引入数据库查询引擎。

---

## 23. 当前已知文件清单

| 文件 | 破解状态 | 领域 |
|---|---|---|
| `shs.tnf` / `szs.tnf` / `bjs.tnf` | PARTIAL | security |
| `base.dbf` | PARTIAL | fundamental |
| `infoharbor_block.dat` | FULL | block |
| `tdxzs3.cfg` | FULL | block |
| `needini.dat` | FULL | calendar |
| `gbbq` | FULL | corporate_action |
| `gbbq.map` | FULL | corporate_action |
| `*.day` | PARTIAL | marketdata |
| `*.lc1` / `*.lc5` | FULL | marketdata |

---

## 24. 后续待讨论事项

以下内容尚未最终确定，后续需单独讨论：

1. ParseResult 的最终字段结构；
2. Repository 接口细节；
3. DataFrame 字段命名规范；
4. pandas/polars/arrow 的具体导出实现；
5. SQLite/DuckDB/Parquet 缓存方案；
6. 复权因子计算 API；
7. 全市场批量读取 API；
8. 文件自动发现机制；
9. 插件机制是否需要；
10. 日志系统；
11. CLI 工具是否纳入项目；
12. 测试样本文件管理方式。
