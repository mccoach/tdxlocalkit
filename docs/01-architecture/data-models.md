# TDXLocalKit 数据模型草案

> 本文档定义 TDXLocalKit 中主要领域模型的初步设计。当前为草案，字段会随着解析验证继续调整。

---

## 1. 模型设计原则

1. 字段名使用英文 snake_case；
2. 保留原始字段；
3. 未知字段不丢弃；
4. 字段单位明确；
5. 可疑字段标注可信度；
6. 跨文件关联使用 `SecurityId`；
7. 默认模型不依赖 pandas。

---

## 2. Market

```python
class Market(Enum):
    SZ = 0
    SH = 1
    BJ = 2
```

字段：

| 属性 | 示例 | 说明 |
|---|---|---|
| `id` | `1` | 通达信市场编号 |
| `prefix` | `sh` | 通达信市场前缀 |
| `tnf_file` | `shs.tnf` | 对应证券档案文件 |

---

## 3. SecurityId

```python
@dataclass(frozen=True)
class SecurityId:
    market: Market
    code: str
```

示例：

```python
SecurityId(Market.SH, "600519")
```

**标准字符串形式：**

```text
sh.600519
sz.000001
bj.920001
```

规则：

- 市场前缀小写，与通达信文件目录前缀一致；
- 以 `.` 分隔市场与代码；
- 代码为 6 位数字；
- 分隔符有助于未来扩展更多市场或数据源。

**TDX 文件 stem 形式（用于路径拼接）：**

```text
sh600519    →    sh600519.day / sh600519.lc1 / sh600519.lc5
```

**应提供的方法：**

```python
sid.standard        # "sh.600519"
sid.tdx_stem        # "sh600519"
sid.filename("day") # "sh600519.day"
str(sid)            # "sh.600519"

SecurityId.from_string("sh.600519")
SecurityId.from_string("sh600519")
SecurityId.from_string("SH600519")
SecurityId.from_string("600519.sh")
```

**输入兼容性：**

`from_string` 应兼容以下格式，内部统一归一化：

| 输入格式 | 示例 |
|---|---|
| 标准形式 | `sh.600519` |
| 无分隔符小写 | `sh600519` |
| 无分隔符大写 | `SH600519` |
| 后缀形式 | `600519.sh` / `600519.SH` |

---

## 4. Security

证券基础档案。

```python
@dataclass
class Security:
    security_id: SecurityId
    code: str
    market: Market
    name: str
    pinyin: str | None
    security_type: SecurityType | None
    prev_close: float | None
    raw: dict
    unknown: dict
```

字段说明：

| 字段 | 说明 |
|---|---|
| `security_id` | 标准证券唯一标识 |
| `code` | 6 位证券代码 |
| `market` | 市场 |
| `name` | 证券名称 |
| `pinyin` | 拼音缩写 |
| `security_type` | 推断证券类型 |
| `prev_close` | 昨收价 |
| `raw` | 原始字段 |
| `unknown` | 未知字段 |

---

## 5. FundamentalSnapshot

基本面快照。

```python
@dataclass
class FundamentalSnapshot:
    security_id: SecurityId
    report_date: date | None
    total_share: float | None
    float_share: float | None
    industry_code: str | None
    region_code: str | None
    raw: dict
    unknown: dict
```

---

## 6. Block

板块定义。

```python
@dataclass
class Block:
    block_code: str
    name: str
    system: str
    block_type: str | None
    parent_code: str | None
    raw: dict
```

---

## 7. BlockMember

板块成分。

```python
@dataclass
class BlockMember:
    block_code: str
    security_id: SecurityId
    order: int | None
    raw: dict
```

---

## 8. TradingCalendar

交易日历模型。

```python
@dataclass
class Holiday:
    date: date
    reason: str | None = None
    raw: dict | None = None
```

---

## 9. CorporateAction

除权除息与股本变迁。

```python
@dataclass
class CorporateAction:
    security_id: SecurityId
    date: date
    category: int
    category_name: str | None
    values: dict
    raw: dict
```

---

## 10. KLineRecord

K 线记录。

```python
@dataclass
class KLineRecord:
    security_id: SecurityId
    datetime: datetime | date
    open: float
    high: float
    low: float
    close: float
    amount: float
    volume: float
    raw_volume: int | float | None
    raw: dict
    unknown: dict
```

---

## 11. AdjustedKLineRecord

复权 K 线记录。

```python
@dataclass
class AdjustedKLineRecord:
    security_id: SecurityId
    datetime: datetime | date
    open: float
    high: float
    low: float
    close: float
    amount: float
    volume: float
    adjust: str
    factor: float
    raw: dict
```
