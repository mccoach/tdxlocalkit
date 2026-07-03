# TDXLocalKit API 设计草案

> 本文档描述 TDXLocalKit 预期对外 API 的设计方向。当前为草案，后续实现过程中可调整，但重大调整应记录 ADR。

---

## 1. API 设计目标

TDXLocalKit 的 API 应具备：

1. 易用性；
2. 一致性；
3. 可扩展性；
4. 类型清晰；
5. 不隐藏底层数据；
6. 不强制依赖 pandas；
7. 支持原始解析与高层查询两种使用方式。

---

## 2. 统一入口

推荐使用：

```python
from tdxlocalkit import TdxLocal

tdx = TdxLocal("D:/your_tdx_path")
```

其中路径为通达信安装目录或本地数据根目录。

**重要说明：通达信安装目录名由用户自定义，不固定。**
TDXLocalKit 通过识别根目录下固定的子目录结构（`T0002/hq_cache/` 和 `vipdoc/`）来确认有效根目录，与根目录本身的名称无关。

**路径容错说明：**

`TdxLocal` 对传入路径具备自动识别和修正能力。以下路径均可被正确处理：

```python
# 假设通达信安装在 D:/mytdx（名称仅为示例，实际由用户决定）

TdxLocal("D:/mytdx")                    # 正确根目录，直接使用
TdxLocal("D:/mytdx/")                   # 尾斜杠，自动规范化
TdxLocal("D:/mytdx/vipdoc")             # 子目录，自动向上修正
TdxLocal("D:/mytdx/T0002/hq_cache")     # 子目录，自动向上修正
TdxLocal("D:/")                         # 父目录，自动向下搜索
TdxLocal(r"D:\mytdx")                   # 反斜杠，自动规范化
TdxLocal("~/mytdx")                     # 家目录，自动展开
```

自动修正时会发出 `TdxRootWarning`，可通过以下方式关闭自动修正：

```python
tdx = TdxLocal("D:/your_tdx_path", auto_locate=False)
tdx = TdxLocal("D:/your_tdx_path", strict=True)
```

路径无法识别时，抛出 `TdxRootNotFoundError` 并附带诊断信息。

如需手动诊断路径问题：

```python
from tdxlocalkit.io import TdxRootDiagnostic

print(TdxRootDiagnostic().diagnose("D:/your_tdx_path"))
```

---

## 3. 功能入口

```python
tdx.securities
tdx.fundamentals
tdx.blocks
tdx.calendar
tdx.actions
tdx.marketdata
```

---

## 4. 证券基础档案 API

```python
tdx.securities.all()
tdx.securities.by_market("sh")
tdx.securities.get("sh", "600519")
tdx.securities.get("sh.600519")
tdx.securities.search(name="茅台")
tdx.securities.classify("sh", "600519")
```

预期返回：

- `Security`
- `list[Security]`
- `ParseResult`

---

## 5. 基本面 API

```python
tdx.fundamentals.all()
tdx.fundamentals.get("sh", "600519")
tdx.fundamentals.get("sh.600519")
tdx.fundamentals.by_market("sz")
```

预期返回：

- `FundamentalSnapshot`
- `list[FundamentalSnapshot]`

---

## 6. 板块 API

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

预期返回：

- `Block`
- `BlockMember`
- `BlockTree`

---

## 7. 交易日历 API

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

## 8. 除权除息与股本变迁 API

```python
tdx.actions.all()
tdx.actions.by_security("sh", "600519")
tdx.actions.by_security("sh.600519")
tdx.actions.dividends("sh", "600519")
tdx.actions.capital_changes("sh", "600519")
tdx.actions.latest_capital("sh", "600519")
```

---

## 9. 行情 API

### 9.1 日线

```python
tdx.marketdata.daily("sh", "600519")
tdx.marketdata.daily("sh.600519")
tdx.marketdata.daily("sh", "600519", start="2020-01-01", end="2025-12-31")
tdx.marketdata.daily("sh.600519", start="2020-01-01", end="2025-12-31")
tdx.marketdata.daily("sh", "600519", last=250)
tdx.marketdata.daily("sh.600519", last=250)
```

### 9.2 分钟线

```python
tdx.marketdata.minute("sz", "300760", freq="1m")
tdx.marketdata.minute("sz.300760", freq="1m")
tdx.marketdata.minute("sz", "300760", freq="5m")
tdx.marketdata.minute("sz.300760", freq="5m")
tdx.marketdata.minute("sz", "300760", freq="5m", start="2025-01-01")
```

### 9.3 复权行情

```python
tdx.marketdata.daily_adjusted("sh", "600519", adjust="qfq")
tdx.marketdata.daily_adjusted("sh.600519", adjust="qfq")
tdx.marketdata.daily_adjusted("sh", "600519", adjust="hfq")
tdx.marketdata.daily_adjusted("sh.600519", adjust="hfq")
```

---

## 10. 底层 Parser API

应允许高级用户直接调用 parser。

```python
from tdxlocalkit.domain.security.tnf import TnfParser

parser = TnfParser()
result = parser.parse("T0002/hq_cache/shs.tnf")
```

注意：底层 parser 接收的是具体文件路径，不负责根目录自动识别。
根目录识别由 `TdxLocal` 和 `TdxRootLocator` 负责。

---

## 11. 导出 API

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

---

## 12. 返回类型原则

默认返回项目内部模型，不默认返回 DataFrame。

可通过参数指定：

```python
tdx.marketdata.daily("sh", "600519", output="records")
tdx.marketdata.daily("sh.600519", output="records")
tdx.marketdata.daily("sh", "600519", output="pandas")
tdx.marketdata.daily("sh.600519", output="pandas")
tdx.marketdata.daily("sh", "600519", output="polars")
```

其中 `output="pandas"` 需要安装可选依赖。

---

## 13. 稳定性分级

API 应标注稳定性：

| 等级 | 含义 |
|---|---|
| Stable | 稳定 API |
| Experimental | 实验 API |
| Internal | 内部 API，不保证兼容 |
| Deprecated | 即将废弃 |

---

## 14. 路径相关 API

### 14.1 根目录验证

```python
from tdxlocalkit.io import TdxRootLocator

locator = TdxRootLocator()
root = locator.locate("D:/your_tdx_path/vipdoc")
```

返回修正后的根目录路径。

注意：根目录名称由用户自定义，`TdxRootLocator` 仅根据固定子目录结构识别根目录。

---

### 14.2 路径诊断

```python
from tdxlocalkit.io import TdxRootDiagnostic

report = TdxRootDiagnostic().diagnose("D:/your_tdx_path")
print(report)
```

---

### 14.3 SecurityId 路径转换

```python
from tdxlocalkit.domain.common import SecurityId, Market

sid = SecurityId(market=Market.SH, code="600519")

sid.standard        # "sh.600519"
sid.tdx_stem        # "sh600519"
sid.filename("day") # "sh600519.day"
str(sid)            # "sh.600519"

SecurityId.from_string("sh.600519")
SecurityId.from_string("sh600519")
SecurityId.from_string("SH600519")
SecurityId.from_string("600519.sh")
```
