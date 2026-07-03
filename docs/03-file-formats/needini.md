# needini.dat 节假日文件格式说明

## 1. 基本信息

| 项目 | 内容 |
|---|---|
| 文件名 | `needini.dat` |
| 所属领域 | calendar |
| 文件类型 | INI 风格文本文件 |
| 破解状态 | FULL |
| 编码 | 通常为 GBK 或 ANSI |
| Parser | `domain/calendar/needini.py` |
| FileSpec | `domain/calendar/spec.py` |

---

## 2. 文件路径

路径为相对于 TDX 根目录的相对路径：

```text
T0002/hq_cache/needini.dat
```

TDX 根目录名称由用户自定义，不固定。

---

## 3. 文件结构

`needini.dat` 是类似 INI 的文本文件。

核心内容通常包含：

```text
[YYYY]
NUM=...
Y1=...
Y2=...
...
```

其中：

- 年份段表示某一年；
- `NUM` 表示该年份休市日期数量；
- `Y1`、`Y2` 等表示具体休市日期。

---

## 4. 字段定义

| 字段 | 说明 | 可信度 |
|---|---|---|
| `year` | 年份 | CONFIRMED |
| `num` | 休市日期数量 | CONFIRMED |
| `date` | 休市日期 | CONFIRMED |
| `raw_key` | 原始键名，如 `Y1` | CONFIRMED |
| `raw` | 原始行或原始段 | CONFIRMED |

---

## 5. 解析规则

1. 按文本文件读取；
2. 解析年份 section；
3. 读取 `NUM`；
4. 读取所有 `Y` 开头的日期项；
5. 将日期转换为 `date`；
6. 构造 `Holiday`；
7. 如果 `NUM` 与实际 `Y` 行数量不一致，记录 warning。

---

## 6. 交易日判断规则

`needini.dat` 只记录节假日或特殊休市日。

判断交易日时应结合：

1. 是否为周末；
2. 是否在 `needini.dat` 休市列表中；
3. 未来如有调休交易日文件，应再扩展。

基础判断：

```text
is_trading_day = not weekend and not holiday
```

---

## 7. 校验规则

| 规则 | 处理 |
|---|---|
| 文件不存在 | 可抛异常，也可按无节假日处理，取决于调用模式 |
| section 年份非法 | warning |
| 日期非法 | warning |
| NUM 与 Y 行数量不一致 | warning |
| 编码失败 | 编码回退并记录 warning |

---

## 8. 未知字段

如果文件中存在非标准 key：

1. 保留到 `raw`；
2. 不影响已知节假日解析；
3. 记录 warning 或 debug 信息；
4. 后续确认含义后补充文档。

---

## 9. 关联文件

| 文件 | 关系 |
|---|---|
| `*.day` | 日线行情日期校验 |
| `*.lc1` / `*.lc5` | 分钟线日期校验 |
| `gbbq` | 除权除息日期校验 |

---

## 10. 测试要求

1. 测试年份 section；
2. 测试 `NUM`；
3. 测试 `Y` 日期；
4. 测试 NUM 不一致 warning；
5. 测试周末判断；
6. 测试交易日判断；
7. 测试前后交易日计算。

---

## 11. 待确认问题

1. 是否存在调休交易日；
2. 是否存在半日市标记；
3. 不同版本文件编码是否一致；
4. 缺失 `needini.dat` 时默认策略。
