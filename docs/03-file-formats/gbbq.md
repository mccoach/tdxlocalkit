# gbbq 除权除息与股本变迁文件格式说明

## 1. 基本信息

| 项目 | 内容 |
|---|---|
| 文件名 | `gbbq` |
| 所属领域 | corporate_action |
| 文件类型 | 加密二进制定长记录 |
| 破解状态 | FULL |
| 加密算法 | Blowfish |
| 字节序 | little-endian |
| 记录长度 | 29 字节 |
| Parser | `domain/corporate_action/gbbq.py` |
| FileSpec | `domain/corporate_action/spec.py` |

---

## 2. 文件路径

路径为相对于 TDX 根目录的相对路径：

```text
T0002/hq_cache/gbbq
```

TDX 根目录名称由用户自定义，不固定。

---

## 3. 文件结构

文件整体为加密二进制。

解密后结构：

```text
文件头：4 字节记录数
记录区：每条记录 29 字节
```

文件大小校验：

```text
decrypted_size == 4 + count * 29
```

---

## 4. 加密说明

`gbbq` 使用 Blowfish 加密。

要求：

1. 解密逻辑放在 `crypto/blowfish.py`；
2. 密钥表放在 `crypto/keys.py`；
3. parser 不得硬编码加密算法细节；
4. 解密失败应抛出 `TdxCryptoError`；
5. 解密后的原始字节必要时可保留用于调试。

---

## 5. 字段定义

每条记录 29 字节。

当前字段定义：

| 字段 | 说明 | 可信度 |
|---|---|---|
| `date` | 事件日期 | CONFIRMED |
| `code` | 证券代码 | CONFIRMED |
| `market` | 市场 | CONFIRMED |
| `category` | 事件类别 | CONFIRMED |
| `values` | 事件相关数值字段 | CONFIRMED |
| `raw` | 原始字段 | CONFIRMED |

---

## 6. category 类型

常见 category 包括：

| category | 含义 |
|---:|---|
| 1 | 除权除息 |
| 2 | 送配股上市 |
| 3 | 非流通股上市 |
| 4 | 未知或待确认 |
| 5 | 股本变化 |
| 6 | 增发新股 |
| 7 | 股份回购 |
| 8 | 增发新股上市 |
| 9 | 转配股上市 |
| 10 | 可转债转股价 |
| 其他 | 未知类型 |

具体类别含义后续应以样本验证为准。

---

## 7. 解析规则

1. 读取加密文件；
2. 使用 Blowfish 解密；
3. 读取 4 字节记录数；
4. 按 29 字节切分记录；
5. 解析日期、代码、市场、category 和数值字段；
6. 构造 `CorporateAction`；
7. 通过 market + code 构造 `SecurityId`；
8. 对未知 category 记录 warning，但不得丢弃记录。

---

## 8. 校验规则

| 规则 | 处理 |
|---|---|
| 文件不存在 | 抛出 `TdxFileNotFoundError` |
| 解密失败 | 抛出 `TdxCryptoError` |
| `decrypted_size != 4 + count * 29` | 抛出 `TdxFileFormatError` |
| 日期非法 | warning |
| code 非 6 位 | warning |
| category 未知 | warning，但保留记录 |

---

## 9. 未知字段

即使当前标记为 FULL，仍应：

1. 保留原始 29 字节；
2. 保留原始数值字段；
3. 对未知 category 保留完整记录；
4. 后续如发现新增类别，更新枚举和文档。

---

## 10. 关联文件

| 文件 | 关系 |
|---|---|
| `gbbq.map` | 辅助索引或映射 |
| `*.day` | 用于前复权、后复权计算 |
| `tnf` | 证券基础信息 |
| `needini.dat` | 日期合法性辅助校验 |

---

## 11. 测试要求

1. 测试解密；
2. 测试记录数；
3. 测试记录长度；
4. 测试 category 解析；
5. 测试未知 category；
6. 测试 `SecurityId` 构造；
7. 测试复权计算所需字段。

---

## 12. 待确认问题

1. 所有 category 的准确含义；
2. 每类 category 下 values 的字段含义；
3. 单位是否全部一致；
4. 不同通达信版本密钥是否变化。
