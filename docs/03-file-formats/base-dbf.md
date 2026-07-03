# base.dbf 基本面文件格式说明

## 1. 基本信息

| 项目 | 内容 |
|---|---|
| 文件名 | `base.dbf` |
| 所属领域 | fundamental |
| 文件类型 | DBF |
| 破解状态 | PARTIAL |
| 编码 | 通常为 GBK |
| Parser | `domain/fundamental/base_dbf.py` |
| FileSpec | `domain/fundamental/spec.py` |

---

## 2. 文件路径

路径为相对于 TDX 根目录的相对路径：

```text
T0002/hq_cache/base.dbf
```

TDX 根目录名称由用户自定义，不固定。

---

## 3. 文件结构

`base.dbf` 是 DBF 文件。

解析应依赖通用 DBF reader，并保留原始字段名。

---

## 4. 字段定义

当前字段含义仍需进一步确认。

常见字段示例：

| 原始字段 | 模型字段 | 说明 | 可信度 |
|---|---|---|---|
| `GPDM` | `code` | 证券代码 | CONFIRMED |
| `GPMC` | `name` | 证券名称 | CONFIRMED |
| `ZGB` | `total_share` | 总股本 | INFERRED |
| `LTGB` | `float_share` | 流通股本 | INFERRED |
| `SSHY` | `industry_code` | 行业代码 | INFERRED |
| `DQ` | `region_code` | 地域代码 | INFERRED |
| `GJG` | `unknown_gjg` | 含义存疑 | UNKNOWN |
| `ZGG` | `unknown_zgg` | 含义存疑 | UNKNOWN |

---

## 5. 解析规则

1. 使用 DBF reader 打开文件；
2. 保留原始 DBF 字段名和值；
3. 构造 `FundamentalSnapshot`；
4. 通过市场推断或外部证券档案关联构造 `SecurityId`；
5. 存疑字段放入 `unknown`；
6. 原始记录放入 `raw`。

---

## 6. 校验规则

| 规则 | 处理 |
|---|---|
| DBF 文件打不开 | 抛出 `TdxFileFormatError` |
| 字段缺失 | warning |
| 记录数与头部不一致 | warning 或 error |
| code 非 6 位 | warning |
| 编码失败 | 编码回退并记录 warning |

---

## 7. 未知字段

`base.dbf` 中仍有多个字段含义未确认。

要求：

1. 原始 DBF 字段必须保留；
2. 存疑字段不得映射为确定业务字段；
3. 推测字段必须标注 `INFERRED`；
4. 完全未知字段放入 `unknown`。

---

## 8. 关联文件

| 文件 | 关系 |
|---|---|
| `tnf` | 用于补充市场和证券名称 |
| `tdxzs3.cfg` | 行业分类可能有关联 |
| `infoharbor_block.dat` | 地域/行业板块可能有关联 |

---

## 9. 测试要求

1. 测试 DBF 打开；
2. 测试字段读取；
3. 测试编码；
4. 测试未知字段保留；
5. 测试 SecurityId 关联；
6. 测试异常 DBF 文件。

---

## 10. 待确认问题

1. `GJG` 字段含义；
2. `ZGG` 字段含义；
3. 股本单位；
4. 行业与地域字段完整映射关系。
