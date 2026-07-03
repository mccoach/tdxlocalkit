# infoharbor_block.dat 板块定义与成分文件格式说明

## 1. 基本信息

| 项目 | 内容 |
|---|---|
| 文件名 | `infoharbor_block.dat` |
| 所属领域 | block |
| 文件类型 | 二进制文件 |
| 破解状态 | FULL |
| 字节序 | little-endian |
| Parser | `domain/block/infoharbor_block.py` |
| FileSpec | `domain/block/spec.py` |

---

## 2. 文件路径

路径为相对于 TDX 根目录的相对路径：

```text
T0002/hq_cache/infoharbor_block.dat
```

TDX 根目录名称由用户自定义，不固定。

---

## 3. 文件结构

该文件用于保存通达信信息地雷或系统板块相关的板块定义与成分关系。

具体结构可能按板块分组：

```text
文件头
板块记录 1
  成分记录 1
  成分记录 2
  ...
板块记录 2
  成分记录 1
  成分记录 2
  ...
```

当前状态标记为 FULL，但仍应保留原始字段，以便应对版本差异。

---

## 4. 字段定义

### 4.1 板块字段

| 字段 | 说明 | 可信度 |
|---|---|---|
| `block_code` | 板块代码 | CONFIRMED |
| `name` | 板块名称 | CONFIRMED |
| `system` | 板块系统来源 | CONFIRMED |
| `member_count` | 成分数量 | CONFIRMED |
| `raw` | 原始字段 | CONFIRMED |

### 4.2 成分字段

| 字段 | 说明 | 可信度 |
|---|---|---|
| `block_code` | 板块代码 | CONFIRMED |
| `security_id` | 成分证券唯一标识 | CONFIRMED |
| `code` | 证券代码 | CONFIRMED |
| `market` | 市场 | CONFIRMED |
| `order` | 成分顺序 | INFERRED |
| `raw` | 原始字段 | CONFIRMED |

---

## 5. 解析规则

1. 读取文件头；
2. 按板块记录解析；
3. 每个板块记录包含若干成分；
4. 成分证券必须构造 `SecurityId`；
5. 成分不能只保存 6 位代码；
6. 原始字段应保留到 `raw`；
7. 如果板块成分数量与实际解析数量不一致，应记录 warning。

---

## 6. 校验规则

| 规则 | 处理 |
|---|---|
| 文件不存在 | 抛出 `TdxFileNotFoundError` |
| 文件头异常 | 抛出 `TdxFileFormatError` |
| 板块代码为空 | warning |
| 成分代码不是 6 位 | warning |
| 成分数量不一致 | warning |
| 市场无法识别 | warning 或 error |

---

## 7. 未知字段

虽然该文件当前标记为 FULL，仍要求：

1. 保留原始板块记录；
2. 保留原始成分记录；
3. 对版本差异字段放入 `unknown`；
4. 不得丢弃额外字节。

---

## 8. 关联文件

| 文件 | 关系 |
|---|---|
| `tnf` | 用于补充证券名称和类型 |
| `tdxzs3.cfg` | 可能与指数/行业板块层级有关 |
| `base.dbf` | 可补充基本面分类信息 |

---

## 9. 测试要求

1. 测试板块数量；
2. 测试板块代码和名称；
3. 测试成分数量；
4. 测试 `SecurityId` 构造；
5. 测试成分数量不一致 warning；
6. 测试原始字段保留。

---

## 10. 待确认问题

1. 不同通达信版本是否存在结构差异；
2. `system` 字段完整枚举；
3. 是否包含隐藏板块或过期板块。
