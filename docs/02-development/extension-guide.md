# TDXLocalKit 扩展指南

> 本文档说明如何在 TDXLocalKit 中新增文件解析器、新增领域模块、新增导出格式或扩展已有功能。

---

## 1. 扩展原则

新增功能时必须遵守：

1. 不破坏模块边界；
2. 不在 parser 中加入复杂业务逻辑；
3. 不丢弃未知字段；
4. 不强制引入 pandas；
5. 新增文件必须有 FileSpec；
6. 新增 parser 必须有测试；
7. 新增格式必须有文档；
8. 必要时新增 ADR。

---

## 2. 新增文件解析器流程

新增一个通达信文件解析器时，应按以下步骤：

```text
1. 确定文件所属领域
2. 在 docs/file-format-specs/ 下新增或更新格式文档
3. 在对应 domain/{domain}/spec.py 中新增 FileSpec
4. 在对应 domain/{domain}/ 下新增 parser 文件
5. 定义或更新领域模型
6. 编写单元测试
7. 更新 architecture.md 文件映射表
8. 必要时更新 API 文档
9. 如涉及架构决策，新增 ADR
```

---

## 3. 新增领域模块

当新增文件无法归入现有领域时，可以新增领域模块。

新增前必须确认：

1. 是否确实是新的业务领域；
2. 是否只是已有领域的子功能；
3. 是否会引入跨领域依赖；
4. 是否需要 Repository 或 Service；
5. 是否需要 ADR。

新增领域模块时，应包含：

```text
domain/new_domain/
├── __init__.py
├── models.py
├── enums.py
├── xxx_parser.py
├── repository.py
└── spec.py
```

---

## 4. 新增 FileSpec

FileSpec 示例：

```python
NEW_SPEC = FileSpec(
    name="new_file",
    domain="security",
    format=FileFormat.FIXED_BINARY,
    relative_paths=("T0002/hq_cache/new_file.dat",),
    status=CrackStatus.PARTIAL,
    encoding=None,
    endian="little",
    header_size=0,
    record_size=32,
    description="示例文件",
)
```

注意：`relative_paths` 必须使用相对于 TDX 根目录的相对路径，不得包含具体安装目录名称。

---

## 5. 未知字段扩展

如果新增文件存在未知字段：

1. 必须保留原始字节；
2. 必须在文档中说明偏移、长度、样本值；
3. 可暂命名为 `unknown_1`、`unknown_2`；
4. 不得直接丢弃；
5. 如果推测含义，应标注 `INFERRED`；
6. 如果完全未知，应标注 `UNKNOWN`。

---

## 6. 新增导出格式

新增导出格式应放在：

```text
export/
```

例如：

```text
export/pandas.py
export/polars.py
export/arrow.py
export/json.py
```

要求：

1. 不影响核心 parser；
2. 依赖必须是可选依赖；
3. 未安装依赖时给出清晰错误；
4. 不得让 domain 层依赖 export 层。

---

## 7. 新增高层 API

高层 API 应放在：

```text
client/
```

或对应领域的：

```text
repository.py
service.py
```

原则：

1. 不改变底层 parser 行为；
2. 不隐藏原始数据；
3. 支持返回原始记录；
4. 支持可选 output；
5. 文档中说明返回类型。

---

## 8. 新增测试

新增功能至少应包含：

```text
tests/unit/domain/{domain}/test_xxx.py
tests/fixtures/{domain}/...
```

测试内容：

1. 正常解析；
2. 空文件；
3. 文件不存在；
4. 文件大小异常；
5. 未知字段保留；
6. warning 触发；
7. 关键字段值校验。

---

## 9. 扩展检查清单

新增功能前检查：

```text
[ ] 是否确定所属领域？
[ ] 是否新增或更新 FileSpec？
[ ] 是否保留未知字段？
[ ] 是否有文件格式文档？
[ ] 是否有单元测试？
[ ] 是否有异常测试？
[ ] 是否违反依赖方向？
[ ] 是否引入了不必要强依赖？
[ ] 是否需要更新 architecture.md？
[ ] 是否需要新增 ADR？
[ ] 接受路径参数时是否使用了 pathlib.Path 并规范化？
[ ] 路径无效时是否给出了清晰的错误信息？
[ ] 是否在 parser 层（而非 client 层）做了不该做的路径验证？
[ ] 是否避免了对 TDX 根目录名称的硬编码？
```
