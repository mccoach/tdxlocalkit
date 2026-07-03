# TDXLocalKit 开发规范

> 本文档规定 TDXLocalKit 的代码组织、命名、解析器开发、字段处理、错误处理、测试和文档维护规范。

---

## 1. 基本原则

所有开发应遵守：

1. 架构优先；
2. 领域边界清晰；
3. 数据正确性优先；
4. 未知字段不得丢弃；
5. 核心层不得强制依赖 pandas；
6. 新增文件必须有 FileSpec；
7. 新增解析器必须有测试；
8. 新增或修改格式规则必须同步更新文档；
9. 重大架构变化必须新增 ADR。

---

## 2. 代码风格

### 2.1 命名风格

| 类型 | 规则 | 示例 |
|---|---|---|
| 包名 | 小写，下划线尽量少 | `marketdata` |
| 模块名 | 小写蛇形 | `base_dbf.py` |
| 类名 | PascalCase | `TnfParser` |
| 函数名 | snake_case | `parse_record` |
| 变量名 | snake_case | `record_size` |
| 常量 | 大写蛇形 | `TNF_RECORD_SIZE` |
| 枚举名 | PascalCase | `Market` |
| 枚举值 | 大写 | `Market.SH` |

---

### 2.2 字段命名

项目内部统一使用英文 snake_case。

示例：

```python
prev_close
total_share
float_share
block_code
security_type
market_id
```

原始字段可保留原文件字段名：

```python
raw = {
    "GPDM": "600519",
    "ZGB": 125619.78,
}
```

---

## 3. 类型标注

所有公开函数、核心模型、Parser、Repository 应添加类型标注。

推荐使用：

```python
from dataclasses import dataclass
from datetime import date, datetime
from typing import Iterator, Iterable, Literal
```

---

## 4. Parser 开发规范

### 4.1 Parser 职责

Parser 只负责：

- 读取文件；
- 校验基础格式；
- 解码；
- 解包；
- 生成原始或基础领域记录；
- 记录 warning；
- 保留未知字段。

Parser 不负责：

- 跨文件关联；
- 复权；
- 复杂业务推断；
- 数据库写入；
- DataFrame 转换；
- 网络下载；
- 路径修正或根目录验证。

---

### 4.2 Parser 命名

文件：

```text
tnf.py
base_dbf.py
infoharbor_block.py
tdxzs3.py
needini.py
gbbq.py
gbbq_map.py
day.py
minute.py
```

类名：

```python
TnfParser
BaseDbfParser
InfoHarborBlockParser
Tdxzs3Parser
NeedIniParser
GbbqParser
GbbqMapParser
DayParser
MinuteParser
```

---

### 4.3 Parser 返回值

Parser 应返回 `ParseResult`。

```python
result = parser.parse(path)
records = result.records
warnings = result.warnings
metadata = result.metadata
```

不建议直接返回 pandas DataFrame。

---

### 4.4 Parser 必须提供的能力

每个 Parser 至少应具备：

1. `parse(path)`；
2. 文件存在性检查；
3. 文件格式基础校验；
4. 编码处理；
5. warning 收集；
6. metadata 返回；
7. 单元测试；
8. 文档说明。

对大文件 parser，建议额外支持：

1. `iter_records(path)`；
2. `read_last(path, n)`；
3. `read_range(path, start, end)`。

---

## 5. FileSpec 规范

每种文件必须定义 FileSpec。

示例：

```python
TNF_SPEC = FileSpec(
    name="tnf",
    domain="security",
    format=FileFormat.FIXED_BINARY,
    relative_paths=(
        "T0002/hq_cache/shs.tnf",
        "T0002/hq_cache/szs.tnf",
        "T0002/hq_cache/bjs.tnf",
    ),
    status=CrackStatus.PARTIAL,
    encoding="ascii/gbk",
    endian="little",
    header_size=50,
    record_size=360,
)
```

注意：`relative_paths` 中的路径均为相对于 TDX 根目录的相对路径，不得包含根目录名称本身。

FileSpec 应放在对应领域模块的 `spec.py` 中。

---

## 6. 未知字段处理规范

未知字段必须保留。

推荐字段：

```python
raw: dict | None = None
unknown: dict | None = None
reserved: dict | None = None
```

原则：

1. 已确认字段放入明确模型字段；
2. 推测字段可放入模型，但必须标注 confidence；
3. 未知字段放入 `unknown`；
4. 原始值尽量放入 `raw`；
5. 不得静默丢弃未解析字节。

---

## 7. 单位处理规范

模型字段应使用实际业务单位。

示例：

| 原始文件 | 原始编码 | 模型字段 |
|---|---|---|
| `.day` 价格 | uint32，需乘系数 | 实际价格 |
| `.day` 成交额 | float32 元 | 元 |
| `.day` 成交量 | 需乘量系数 | 实际量 |
| `.lc1/.lc5` 价格 | float32 元 | 元 |
| `gbbq` 股本 | 万股 | 万股 |
| `base.dbf` 财务 | 推测万元 | 暂按万元并文档标注 |

如果字段单位存疑，必须在文档中标注。

---

## 8. 错误处理规范

### 8.1 致命错误

以下情况应抛异常：

- 文件不存在；
- 文件无法读取；
- 文件结构严重错误；
- 解密失败；
- 必要字段无法解析；
- 不支持的文件格式。

### 8.2 非致命问题

以下情况可记录 warning：

- 未知字段非零；
- 个别记录异常；
- 字段值不在已知枚举；
- 文件存在尾部异常但可继续解析；
- 文本行字段数量异常但可跳过。

---

## 9. 测试要求

每个新增 parser 必须至少有：

1. 正常样本测试；
2. 文件大小校验测试；
3. 字段解析测试；
4. 异常文件测试；
5. 文档中声明的关键规则测试。

---

## 10. 文档同步要求

新增或修改 parser 时，必须同步更新：

1. `docs/architecture.md` 的文件映射；
2. `docs/file-format-specs/` 下对应文档；
3. `docs/development-guideline.md` 中涉及的规则；
4. 必要时新增 ADR。

---

## 11. 可选依赖规范

核心包不得强制依赖：

- pandas；
- polars；
- pyarrow；
- duckdb；
- sqlalchemy。

这些应作为 extras：

```text
tdxlocalkit[pandas]
tdxlocalkit[polars]
tdxlocalkit[arrow]
tdxlocalkit[storage]
tdxlocalkit[all]
```

---

## 12. TDX 根目录处理规范

### 12.1 路径规范化

所有接受路径参数的公开 API，必须在入口处规范化路径：

- 展开 `~`（家目录）；
- 解析相对路径为绝对路径；
- strip 首尾空格；
- 统一使用 `pathlib.Path`；
- 不依赖路径分隔符风格（`/` 或 `\` 均可接受）。

### 12.2 根目录验证职责

根目录验证逻辑统一由 `TdxRootLocator` 负责，不得在其他模块中重复实现路径检测逻辑。

### 12.3 根目录名称不固定

通达信安装目录名由用户自定义，不固定。

代码中不得对根目录名称做任何假设或硬编码。

`TdxRootLocator` 的识别逻辑必须仅依赖根目录下的子目录结构特征（`T0002/hq_cache/` 和 `vipdoc/`），而非目录名称。

### 12.4 错误信息质量要求

当路径无效时，错误信息必须：

- 说明传入路径是什么；
- 说明缺少哪些强特征；
- 给出建议操作；
- 不得只抛出 `FileNotFoundError` 而不附加任何上下文。

### 12.5 自动修正的 warning 要求

当路径被自动修正时，warning 信息必须：

- 说明原始传入路径；
- 说明修正后使用的路径；
- 使用 `TdxRootWarning` 类型，不得使用 `print`。

### 12.6 不得在 parser 层做路径修正

parser 接受的路径应已经是经过验证的绝对路径。

路径修正和验证只在 `client/` 层（`TdxLocal` 初始化时）和 `io/path_resolver.py` 中进行。

### 12.7 当前实现状态

截至 2026-07-03，Phase 1.2 已完成 TDX 根目录识别初版实现。

实现文件：

```text
tdxlocalkit/io/__init__.py
tdxlocalkit/io/filesystem.py
tdxlocalkit/io/path_resolver.py
```

测试文件：

```text
tests/unit/io/__init__.py
tests/unit/io/test_path_resolver.py
```

当前实现的公开对象：

```python
normalize_path
TdxRootCandidate
TdxRootDiagnosticReport
TdxRootDiagnostic
TdxRootLocator
```

当前实现规则：

1. 路径规范化统一由 `normalize_path()` 负责；
2. 根目录验证统一由 `TdxRootLocator` 负责；
3. 根目录诊断统一由 `TdxRootDiagnostic` 负责；
4. 根目录强特征仍为 `T0002/hq_cache/` 和 `vipdoc/`；
5. 根目录名称不得参与判断；
6. 自动修正必须发出 `TdxRootWarning`；
7. 多候选必须抛出 `TdxRootAmbiguousError`；
8. 找不到必须抛出 `TdxRootNotFoundError`；
9. 不得抛出裸 `FileNotFoundError`；
10. `strict=True` 与 `auto_locate=False` 均不得自动修正路径。

本轮没有在 parser 层新增任何根目录识别逻辑。

---

## 12A. Reader 与 formats 工具开发规范

截至 2026-07-03，Phase 1.3 已实现底层 Reader 与通用格式工具初版。

### 12A.1 IO Reader 职责

`tdxlocalkit/io/` 中的 reader 只负责：

1. 文件存在性检查；
2. 文件大小读取；
3. bytes 读取；
4. 二进制 range 读取；
5. 固定长度记录迭代；
6. 文本读取；
7. 编码 fallback。

不得负责：

1. 证券业务规则；
2. 具体文件字段解释；
3. parser warning 收集；
4. pandas / polars / pyarrow 导出；
5. 根目录以外的业务路径推断。

### 12A.2 formats 职责

`tdxlocalkit/formats/` 只负责通用文件结构工具：

1. 定长二进制记录大小校验；
2. 定长记录数量计算；
3. bytes 切分为定长记录；
4. INI-like 文本行解析；
5. K 线二进制文件大小校验。

不得负责：

1. TNF parser；
2. DAY parser；
3. minute parser；
4. needini parser；
5. 领域模型构造；
6. SecurityId 构造。

### 12A.3 错误处理

Reader 与 formats 工具必须使用项目自定义错误：

| 场景 | 错误 |
|---|---|
| 文件不存在 | `TdxFileNotFoundError` |
| 文件读取失败 | `TdxFileFormatError` |
| 文件大小不符合结构 | `TdxFileFormatError` |
| 编码失败 | `TdxDecodeError` |
| 参数非法 | `TdxValidationError` |

不得向项目 API 泄露裸 `FileNotFoundError`。

### 12A.4 测试文件位置

测试文件必须放在：

```text
tests/
```

不得放在：

```text
tdxlocalkit/
```

本轮已将误放的测试文件：

```text
tdxlocalkit/domain/common/test_market.py
tdxlocalkit/domain/common/test_security_id.py
```

迁移到：

```text
tests/unit/domain/common/test_market.py
tests/unit/domain/common/test_security_id.py
```

---

## 13. 禁止事项

禁止：

1. 在 parser 中直接 import pandas；
2. 在 io 层写业务逻辑；
3. 在 core 层 import domain；
4. 丢弃未知字段；
5. 只用 code 作为证券唯一键；
6. 将复权计算写进 `.day` parser；
7. 将 gbbq 解密代码写死在 parser 中；
8. 未写测试就新增解析器；
9. 修改公开 API 不更新文档；
10. 重大架构调整不写 ADR；
11. 在 parser 层做路径修正或根目录验证；
12. 路径无效时只抛出裸 `FileNotFoundError` 而不附加上下文信息；
13. 对根目录名称做任何硬编码或假设。
