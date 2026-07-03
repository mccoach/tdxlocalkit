# TDXLocalKit Repository 设计草案

> 本文档定义 Repository 和 Service 的职责边界、接口风格和实现原则。  
> Parser 负责文件结构解析；Repository 负责基于根目录的数据访问；Service 负责跨文件业务逻辑。

---

## 1. 设计目标

Repository 层目标：

1. 封装文件路径定位；
2. 调用底层 parser；
3. 提供领域内查询能力；
4. 复用解析结果；
5. 保持与 parser 分离；
6. 不引入 pandas 强依赖；
7. 不承担复杂跨领域业务推断；
8. 为 `TdxLocal` 高层 API 提供支撑。

---

## 2. 层次关系

```text
TdxLocal / facade
        ↓
Repository / Service
        ↓
Parser
        ↓
io / formats
        ↓
TDX local files
```

---

## 3. Parser、Repository、Service 的区别

| 层 | 职责 | 不应做 |
|---|---|---|
| Parser | 解析单个文件结构 | 根目录识别、跨文件关联、DataFrame 导出 |
| Repository | 基于根目录访问某领域数据 | 复杂跨领域业务计算 |
| Service | 跨文件、跨领域业务逻辑 | 底层字节解析 |
| Facade | 对外 API 包装 | 文件格式解析细节 |

---

## 4. Repository 通用原则

1. Repository 初始化时接收 `TdxContext` 或根目录；
2. Repository 内部使用 `SecurityId`；
3. Repository 可使用 parser；
4. Repository 可缓存解析结果；
5. Repository 不直接依赖 pandas；
6. Repository 返回内部模型或 `ParseResult`；
7. Repository 不吞掉 parser warning；
8. 文件不存在时给出清晰错误；
9. Repository 不做根目录自动识别，根目录应由 `TdxLocal` 初始化时处理。

---

## 5. 建议基础上下文

```python
@dataclass(frozen=True)
class TdxContext:
    root: Path
    strict: bool = False
    auto_locate: bool = True
```

---

## 6. SecurityRepository

### 6.1 职责

负责证券基础档案访问。

### 6.2 建议接口

```python
class SecurityRepository:
    def all(self) -> list[Security]: ...
    def by_market(self, market: Market | str) -> list[Security]: ...
    def get(self, market: Market | str, code: str) -> Security | None: ...
    def get_by_id(self, security_id: SecurityId | str) -> Security | None: ...
    def search(self, name: str | None = None, code: str | None = None) -> list[Security]: ...
```

### 6.3 路径规则

```text
T0002/hq_cache/shs.tnf
T0002/hq_cache/szs.tnf
T0002/hq_cache/bjs.tnf
```

---

## 7. MarketDataRepository

### 7.1 职责

负责日线、分钟线等行情数据访问。

### 7.2 建议接口

```python
class MarketDataRepository:
    def daily(
        self,
        security_id: SecurityId | str,
        start: date | str | None = None,
        end: date | str | None = None,
        last: int | None = None,
    ) -> list[KLineRecord]: ...

    def minute(
        self,
        security_id: SecurityId | str,
        freq: Literal["1m", "5m"],
        start: date | str | None = None,
        end: date | str | None = None,
        last: int | None = None,
    ) -> list[KLineRecord]: ...
```

### 7.3 路径规则

```text
vipdoc/{market}/lday/{market}{code}.day
vipdoc/{market}/minline/{market}{code}.lc1
vipdoc/{market}/fzline/{market}{code}.lc5
```

---

## 8. CalendarRepository / CalendarService

### 8.1 Repository 职责

读取 `needini.dat` 并返回节假日列表。

### 8.2 Service 职责

提供交易日判断。

### 8.3 建议接口

```python
class CalendarRepository:
    def holidays(self) -> list[Holiday]: ...

class CalendarService:
    def is_holiday(self, value: date | str) -> bool: ...
    def is_weekend(self, value: date | str) -> bool: ...
    def is_trading_day(self, value: date | str) -> bool: ...
    def trading_days(self, start: date | str, end: date | str) -> list[date]: ...
    def previous_trading_day(self, value: date | str) -> date: ...
    def next_trading_day(self, value: date | str) -> date: ...
```

---

## 9. BlockRepository

### 9.1 职责

负责板块定义、板块成分和板块层级访问。

### 9.2 建议接口

```python
class BlockRepository:
    def all(self) -> list[Block]: ...
    def definitions(self) -> list[Block]: ...
    def members(self, block_code: str) -> list[BlockMember]: ...
    def of_security(self, security_id: SecurityId | str) -> list[Block]: ...
    def by_system(self, system: str) -> list[Block]: ...
```

---

## 10. FundamentalRepository

### 10.1 职责

负责基本面快照访问。

### 10.2 建议接口

```python
class FundamentalRepository:
    def all(self) -> list[FundamentalSnapshot]: ...
    def get(self, security_id: SecurityId | str) -> FundamentalSnapshot | None: ...
    def by_market(self, market: Market | str) -> list[FundamentalSnapshot]: ...
```

---

## 11. CorporateActionRepository

### 11.1 职责

负责除权除息和股本变迁访问。

### 11.2 建议接口

```python
class CorporateActionRepository:
    def all(self) -> list[CorporateAction]: ...
    def by_security(self, security_id: SecurityId | str) -> list[CorporateAction]: ...
    def dividends(self, security_id: SecurityId | str) -> list[CorporateAction]: ...
    def capital_changes(self, security_id: SecurityId | str) -> list[CorporateAction]: ...
    def latest_capital(self, security_id: SecurityId | str): ...
```

---

## 12. 缓存策略

初期 Repository 可使用简单内存缓存：

```python
self._cache: dict[str, Any]
```

缓存范围：

1. securities 全量；
2. calendar holidays；
3. block definitions；
4. corporate actions 全量。

不建议初期缓存：

1. 全市场分钟线；
2. 所有日线全量；
3. 大型 DataFrame。

---

## 13. 错误处理

Repository 应：

1. 将底层文件不存在转换为清晰的 `TdxFileNotFoundError`；
2. 保留 parser warnings；
3. 对用户输入格式错误抛 `TdxValidationError`；
4. 不抛裸 `FileNotFoundError`；
5. 不静默返回空列表掩盖严重错误。

---

## 14. 后续待确认

1. Repository 是否返回 `ParseResult` 还是 records；
2. 高层 facade 是否暴露 warnings；
3. 缓存失效策略；
4. `output="pandas"` 应放在 facade 还是 repository；
5. 批量读取失败策略。
