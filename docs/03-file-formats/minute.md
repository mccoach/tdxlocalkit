# 分钟线行情文件格式说明

## 1. 基本信息

| 项目 | 内容 |
|---|---|
| 文件名 | `{market}{code}.lc1` / `{market}{code}.lc5` |
| 所属领域 | marketdata |
| 文件类型 | 二进制定长记录 |
| 破解状态 | FULL |
| 字节序 | little-endian |
| 记录长度 | 32 字节 |
| Parser | `domain/marketdata/minute.py` |
| FileSpec | `domain/marketdata/spec.py` |

---

## 2. 文件路径

路径均为相对于 TDX 根目录的相对路径：

```text
vipdoc/{market}/minline/{market}{code}.lc1
vipdoc/{market}/fzline/{market}{code}.lc5
```

示例：

```text
vipdoc/sh/minline/sh600519.lc1
vipdoc/sz/minline/sz300760.lc1

vipdoc/sh/fzline/sh600519.lc5
vipdoc/sz/fzline/sz300760.lc5
```

其中：

- `.lc1` 为 1 分钟线；
- `.lc5` 为 5 分钟线；
- 文件 stem 对应 `SecurityId.tdx_stem`；
- 标准 SecurityId 字符串为 `sh.600519`。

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

常见分钟线记录结构：

| 字段序号 | 类型 | 字段名 | 说明 | 可信度 |
|---:|---|---|---|---|
| 1 | uint16/int16 | `date_raw` | 日期编码 | CONFIRMED |
| 2 | uint16/int16 | `time_raw` | 时间编码 | CONFIRMED |
| 3 | float32 | `open` | 开盘价 | CONFIRMED |
| 4 | float32 | `high` | 最高价 | CONFIRMED |
| 5 | float32 | `low` | 最低价 | CONFIRMED |
| 6 | float32 | `close` | 收盘价 | CONFIRMED |
| 7 | float32 | `amount` | 成交额 | CONFIRMED |
| 8 | int32/float32 | `volume` | 成交量 | CONFIRMED |
| 9 | int32 | `reserved` | 保留字段或扩展字段 | INFERRED |

---

## 5. 日期时间解析

分钟线日期与时间字段使用通达信编码。

Parser 应将其转换为 Python `datetime`。

要求：

1. 保留原始 `date_raw` 和 `time_raw`；
2. 转换失败时记录 warning；
3. 日期时间字段作为 `KLineRecord.datetime`。

---

## 6. 解析规则

1. 根据 `SecurityId` 和 `freq` 定位文件；
2. `freq="1m"` 使用 `.lc1`；
3. `freq="5m"` 使用 `.lc5`；
4. 按 32 字节读取记录；
5. 解析日期时间和 OHLCV；
6. 返回 `KLineRecord` 列表。

---

## 7. 校验规则

| 规则 | 处理 |
|---|---|
| 文件不存在 | 抛出 `TdxFileNotFoundError` |
| `file_size % 32 != 0` | 抛出 `TdxFileFormatError` 或 warning |
| 时间不在交易时间范围 | warning |
| high < low | warning |
| 价格为负 | warning |

---

## 8. 关联文件

| 文件 | 关系 |
|---|---|
| `tnf` | 证券基础信息 |
| `needini.dat` | 交易日过滤 |
| `gbbq` | 分钟复权时可能使用 |

---

## 9. 测试要求

1. 测试 `.lc1`；
2. 测试 `.lc5`；
3. 测试文件大小校验；
4. 测试日期时间解析；
5. 测试价格字段；
6. 测试按起止日期读取；
7. 测试读取最后 N 条。

---

## 10. 待确认问题

1. 不同版本通达信分钟线日期编码是否完全一致；
2. 成交量字段单位；
3. reserved 字段含义。
