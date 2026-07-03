# ADR-0004：使用 FileSpec 与破解状态管理文件格式

## 状态

Accepted

---

## 背景

TDXLocalKit 需要解析多种通达信本地文件，包括：

- `shs.tnf` / `szs.tnf` / `bjs.tnf`
- `base.dbf`
- `infoharbor_block.dat`
- `tdxzs3.cfg`
- `needini.dat`
- `gbbq`
- `gbbq.map`
- `*.day`
- `*.lc1` / `*.lc5`
- 未来更多未知文件

这些文件存在不同特征：

- 文件格式不同；
- 编码不同；
- 记录长度不同；
- 文件头不同；
- 破解程度不同；
- 字段可信度不同；
- 校验规则不同；
- 关联文件不同。

如果这些信息只散落在 parser 代码和文档中，后续维护会很困难。

因此需要建立统一的文件格式元数据管理机制。

---

## 备选方案

### 方案一：不定义 FileSpec，信息写在 parser 里

优点：

- 初期简单；
- 不需要额外抽象；
- parser 可以独立运行。

缺点：

- 文件格式信息分散；
- 不利于自动发现；
- 不利于生成文档；
- 不利于统一校验；
- 不利于标记破解状态；
- 不利于未来扩展和注册机制。

---

### 方案二：只在文档中记录文件格式

优点：

- 文档清晰；
- 不增加代码复杂度。

缺点：

- 代码无法直接使用；
- 文档和实现容易不一致；
- 无法用于运行时校验；
- 无法统一管理 parser 能力。

---

### 方案三：定义 FileSpec，并配合 CrackStatus 与 FieldConfidence

示例：

```python
TNF_SPEC = FileSpec(
    name="tnf",
    domain="security",
    format=FileFormat.FIXED_BINARY,
    relative_paths=(
        "T0002/hq_cache/shs.tnf",
        "T0002/hq_cache/szs.tnf",
        "T0002/hq_cache/bjs.tnf",
    ),
    status=CrackStatus.PARTIAL,
    encoding="ascii/gbk",
    endian="little",
    header_size=50,
    record_size=360,
)
```

优点：

- 文件格式信息集中；
- 可用于 parser 校验；
- 可用于文档生成；
- 可用于 registry；
- 可标记破解状态；
- 可标记字段可信度；
- 便于未来扩展。

缺点：

- 需要维护 FileSpec；
- 初期实现略复杂；
- 文档和 FileSpec 仍需同步。

---

## 决策

采用方案三。

为每类支持文件定义 FileSpec，并使用：

```python
CrackStatus
FieldConfidence
```

管理文件破解状态和字段可信度。

每个领域模块应有：

```text
domain/{domain}/spec.py
```

用于定义该领域文件的 FileSpec。

---

## 原因

TDXLocalKit 需要长期维护大量文件格式。

FileSpec 是文件格式治理的基础，可以帮助项目：

1. 统一描述文件结构；
2. 统一记录相对路径；
3. 统一记录破解状态；
4. 统一记录记录长度、文件头、编码、字节序；
5. 统一组织 parser；
6. 为后续 registry、自动诊断、文档生成提供基础。

---

## 影响

1. 新增核心模型 `FileSpec`；
2. 新增枚举 `CrackStatus`；
3. 新增枚举 `FieldConfidence`；
4. 每种支持文件必须定义 FileSpec；
5. FileSpec 中的路径必须是相对于 TDX 根目录的相对路径；
6. 不得在 FileSpec 中硬编码用户安装目录；
7. 文件格式文档应与 FileSpec 保持一致；
8. Registry 可基于 FileSpec 汇总当前支持文件。

---

## CrackStatus 定义

```python
class CrackStatus(Enum):
    FULL = "full"
    PARTIAL = "partial"
    UNKNOWN = "unknown"
    EXPERIMENTAL = "experimental"
```

含义：

| 状态 | 含义 |
|---|---|
| FULL | 完全破解，核心字段含义确认 |
| PARTIAL | 部分破解，存在未知字段或存疑字段 |
| UNKNOWN | 未破解 |
| EXPERIMENTAL | 实验性支持，不保证稳定 |

---

## FieldConfidence 定义

```python
class FieldConfidence(Enum):
    CONFIRMED = "confirmed"
    INFERRED = "inferred"
    UNKNOWN = "unknown"
    RESERVED = "reserved"
```

含义：

| 状态 | 含义 |
|---|---|
| CONFIRMED | 已确认 |
| INFERRED | 推测但较可信 |
| UNKNOWN | 未知 |
| RESERVED | 保留字段 |

---

## 后续事项

1. 为当前已知文件补齐 FileSpec；
2. 在 `architecture.md` 中维护 FileSpec 规范；
3. 在 `file-format-specs/` 中维护文件格式说明；
4. 后续考虑实现 FileSpec registry；
5. 测试中校验 FileSpec 与 parser 行为一致；
6. 新增文件解析器时必须同步新增或更新 FileSpec。
