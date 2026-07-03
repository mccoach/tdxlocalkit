# TNF 证券基础档案文件格式说明

## 1. 基本信息

| 项目 | 内容 |
|---|---|
| 文件名 | `shs.tnf` / `szs.tnf` / `bjs.tnf` |
| 所属领域 | security |
| 文件类型 | 二进制定长记录 |
| 破解状态 | PARTIAL |
| 字节序 | little-endian |
| 编码 | 证券名称通常为 GBK，部分字段可能为 ASCII |
| Parser | `domain/security/tnf.py` |
| FileSpec | `domain/security/spec.py` |

---

## 2. 文件路径

路径均为相对于 TDX 根目录的相对路径：

```text
T0002/hq_cache/shs.tnf
T0002/hq_cache/szs.tnf
T0002/hq_cache/bjs.tnf
```

说明：

| 文件 | 市场 |
|---|---|
| `shs.tnf` | 上海市场 |
| `szs.tnf` | 深圳市场 |
| `bjs.tnf` | 北京市场 |

TDX 根目录名称由用户自定义，不固定。

---

## 3. 文件结构

```text
文件头：50 字节
记录区：每条记录 360 字节
```

文件大小校验：

```text
(file_size - 50) % 360 == 0
```

记录数量：

```text
record_count = (file_size - 50) // 360
```

---

## 4. 字段定义

当前字段定义为初步版本，后续需根据样本继续确认。

| 偏移 | 长度 | 类型 | 字段名 | 说明 | 可信度 |
|---:|---:|---|---|---|---|
| 0 | 6 | bytes/string | `code` | 证券代码 | CONFIRMED |
| 6 | 若干 | string | `name` | 证券名称 | CONFIRMED |
| 待确认 | 待确认 | string | `pinyin` | 拼音缩写 | INFERRED |
| 待确认 | 待确认 | numeric | `prev_close` | 昨收价 | INFERRED |
| 待确认 | 待确认 | int | `type_val` | 证券类型相关原始值 | INFERRED |
| 其他 | 若干 | bytes | `unknown` | 未知字段 | UNKNOWN |

---

## 5. 解析规则

1. 先读取 50 字节文件头；
2. 从第 50 字节开始按 360 字节切分记录；
3. 根据文件名推断市场：
   - `shs.tnf` → `Market.SH`
   - `szs.tnf` → `Market.SZ`
   - `bjs.tnf` → `Market.BJ`
4. 每条记录生成 `Security`；
5. 构造 `SecurityId(market, code)`；
6. 字符串输出为 `sh.600519` 形式；
7. 不能只使用 6 位代码作为唯一键。

---

## 6. 校验规则

| 规则 | 处理 |
|---|---|
| 文件不存在 | 抛出 `TdxFileNotFoundError` |
| 文件大小小于 50 | 抛出 `TdxFileFormatError` |
| `(file_size - 50) % 360 != 0` | 记录 warning 或抛异常，取决于严格模式 |
| code 不是 6 位数字 | 记录 warning，跳过或保留异常记录 |
| 名称解码失败 | 使用编码回退并记录 warning |

---

## 7. 未知字段

TNF 文件仍存在未知字段。

要求：

1. 未知字节必须保留；
2. 未知字段不得丢弃；
3. 如果未知字段出现非零值，应记录 warning；
4. 后续确认字段含义后更新本文档。

---

## 8. 关联文件

| 文件 | 关系 |
|---|---|
| `base.dbf` | 通过 SecurityId 关联基本面 |
| `*.day` | 通过 SecurityId 关联日线行情 |
| `gbbq` | 通过 SecurityId 关联除权除息 |
| `infoharbor_block.dat` | 通过 SecurityId 关联板块成分 |

---

## 9. 测试要求

1. 测试 `shs.tnf`、`szs.tnf`、`bjs.tnf`；
2. 测试文件头长度；
3. 测试记录长度；
4. 测试 code/name 解析；
5. 测试 `SecurityId` 构造；
6. 测试未知字段保留；
7. 测试文件大小异常。

---

## 10. 待确认问题

1. `type_val` 的完整枚举含义；
2. 拼音字段准确偏移；
3. 昨收价字段准确偏移与单位；
4. 未知字段含义；
5. 不同通达信版本是否存在结构差异。
