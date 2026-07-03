# 通达信文件格式说明文档目录

本目录用于记录 TDXLocalKit 已知或待解析的通达信本地文件格式。

---

## 1. 文档目的

每种文件格式应有独立文档，记录：

1. 基本信息；
2. 数据覆盖范围；
3. 文件结构；
4. 字段定义；
5. 解析规则；
6. 校验规则；
7. 字段可信度；
8. 关联文件；
9. 注意事项；
10. 测试要求。

**路径说明：**

本目录中所有文件格式文档中的路径均为**相对于通达信根目录的相对路径**。

通达信根目录名称由用户安装时自定义，不固定。
`T0002/hq_cache/`、`vipdoc/` 等子目录结构是固定的，与根目录名称无关。

例如：

| 用户安装路径 | `shs.tnf` 实际路径 |
|---|---|
| `D:/new_tdx` | `D:/new_tdx/T0002/hq_cache/shs.tnf` |
| `C:/tdx` | `C:/tdx/T0002/hq_cache/shs.tnf` |
| `E:/通达信` | `E:/通达信/T0002/hq_cache/shs.tnf` |
| `/home/user/tdx` | `/home/user/tdx/T0002/hq_cache/shs.tnf` |

---

## 2. 当前文件清单

| 文件 | 文档 | 状态 |
|---|---|---|
| `shs.tnf` / `szs.tnf` / `bjs.tnf` | `tnf.md` | 部分破解 |
| `base.dbf` | `base-dbf.md` | 部分破解 |
| `infoharbor_block.dat` | `infoharbor-block.md` | 已破解 |
| `tdxzs3.cfg` | `tdxzs3.md` | 已破解 |
| `needini.dat` | `needini.md` | 已破解 |
| `gbbq` | `gbbq.md` | 已破解 |
| `gbbq.map` | `gbbq-map.md` | 已破解 |
| `*.day` | `day.md` | 部分破解 |
| `*.lc1` / `*.lc5` | `minute.md` | 已破解 |

---

## 3. 文档模板

每个文件格式文档建议包含：

```markdown
# 文件名格式说明

## 1. 基本信息

## 2. 文件路径

## 3. 文件结构

## 4. 字段定义

## 5. 解析规则

## 6. 校验规则

## 7. 未知字段

## 8. 关联文件

## 9. 测试要求

## 10. 待确认问题
```
