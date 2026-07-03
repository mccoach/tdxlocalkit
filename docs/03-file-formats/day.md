# DAY 日线行情文件格式说明

## 1. 基本信息

| 项目 | 内容 |
|---|---|
| 文件名 | `{market}{code}.day` |
| 所属领域 | marketdata |
| 文件类型 | 二进制定长记录 |
| 破解状态 | PARTIAL |
| 字节序 | little-endian |
| 记录长度 | 32 字节 |
| Parser | `domain/marketdata/day.py` |
| FileSpec | `domain/marketdata/spec.py` |

---

## 2. 文件路径

路径均为相对于 TDX 根目录的相对路径：

```text
vipdoc/{market}/lday/{market}{code}.day
```

示例：

```text
vipdoc/sh/lday/sh600519.day
vipdoc/sz/lday/sz000001.day
vipdoc/bj/lday/bj920001.day
```

其中：

- `{market}` 为小写市场前缀：`sh` / `sz` / `bj`；
- `{code}` 为 6 位证券代码；
- 文件 stem 对应 `SecurityId.tdx_stem`；
- 标准 SecurityId 字符串仍为 `sh.600519`。

TDX 根目录名称由用户自定义，不固定。

---

## 3. 文件结构

每条记录 32 字节。

```text
record_count = file_size // 32
```

文件大小校验：

```text
file_size % 32 == 0
```

---

## 4. 字段定义

常见通达信 `.day` 记录结构：

| 字段序号 | 类型 | 字段名 | 说明 | 可信度 |
|---:|---|---|---|---|
| 1 | int32 | `date` | 日期，格式 YYYYMMDD | CONFIRMED |
| 2 | int32 | `open` | 开盘价原始值 | CONFIRMED |
| 3 | int32 | `high` | 最高价原始值 | CONFIRMED |
| 4 | int32 | `low` | 最低价原始值 | CONFIRMED |
| 5 | int32 | `close` | 收盘价原始值 | CONFIRMED |
| 6 | float32 | `amount` | 成交额，通常为元 | CONFIRMED |
| 7 | int32 | `volume` | 成交量原始值 | CONFIRMED |
| 8 | int32 | `unknown_8` | 未知字段 | UNKNOWN |

---

## 5. 价格与成交量规则

价格字段通常需要除以 100：

```text
actual_price = raw_price / 100
```

成交额通常为 float32，单位为元。

成交量单位需结合市场和品种进一步确认。

要求：

1. 模型字段中应保存实际价格；
2. 原始字段应保留在 `raw`；
3. 第 8 字段必须保留为 `unknown_8`；
4. 如果第 8 字段非零，应记录 warning。

---

## 6. 解析规则

1. 根据传入 `SecurityId` 定位文件；
2. 文件路径使用 `sid.tdx_stem`；
3. 按 32 字节读取记录；
4. 解析日期、价格、成交额、成交量；
5. 返回 `KLineRecord`；
6. 保留原始值和未知字段。

---

## 7. 校验规则

| 规则 | 处理 |
|---|---|
| 文件不存在 | 抛出 `TdxFileNotFoundError` |
| `file_size % 32 != 0` | 抛出 `TdxFileFormatError` 或 warning |
| 日期非法 | warning |
| high < low | warning |
| 价格为负 | warning |
| unknown_8 非零 | warning |

---

## 8. 关联文件

| 文件 | 关系 |
|---|---|
| `gbbq` | 用于复权计算 |
| `gbbq.map` | 辅助定位除权除息记录 |
| `tnf` | 证券基础信息 |
| `needini.dat` | 交易日历过滤 |

---

## 9. 测试要求

1. 测试记录长度；
2. 测试价格转换；
3. 测试日期解析；
4. 测试 `SecurityId.tdx_stem` 到文件路径转换；
5. 测试 `unknown_8` 保留；
6. 测试读取最后 N 条；
7. 测试按日期范围读取。

---

## 10. 待确认问题

1. 成交量单位在不同证券类型中的差异；
2. 第 8 字段含义；
3. 停牌日是否存在记录；
4. 北交所文件是否完全一致。
