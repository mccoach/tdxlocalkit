# TDXLocalKit Schema 与字段稳定性策略

> 本文档定义数据模型字段、导出字段、字段单位、字段可信度和兼容性策略。

---

## 1. 设计目标

1. 字段命名稳定；
2. 字段单位明确；
3. 未知字段不丢弃；
4. 字段可信度可追踪；
5. DataFrame 导出 schema 可预测；
6. API 变更可管理；
7. 文件格式逐步破解时可平滑演进。

---

## 2. 字段命名规则

项目内部字段使用英文 snake_case。

示例：

```text
security_id
prev_close
total_share
float_share
block_code
category_name
unknown_8
raw_volume
```

禁止：

```text
camelCase
PascalCase 字段名
中文字段名作为模型字段
模糊缩写
```

原始字段可保留原文件字段名：

```python
raw = {
    "GPDM": "600519",
    "GPMC": "贵州茅台",
}
```

---

## 3. 字段单位规则

模型字段应尽量使用实际业务单位。

| 类型 | 模型单位 |
|---|---|
| 价格 | 元 |
| 成交额 | 元 |
| 日期 | `date` 或 `datetime` |
| 股本 | 按文件确认，未确认时文档标注 |
| 成交量 | 未确认时保留 raw 与推断字段 |

如果单位不确定：

1. 字段标注 `INFERRED`；
2. 文档写入待确认；
3. 保留 raw 值；
4. 不应伪装为 CONFIRMED。

---

## 4. raw / unknown / reserved 策略

| 字段 | 含义 |
|---|---|
| `raw` | 原始字段和值 |
| `unknown` | 未知含义字段 |
| `reserved` | 保留字段 |
| `raw_bytes` | 原始字节 |

原则：

1. 未知字段不得丢弃；
2. 原始字段应尽量保留；
3. 未解析字节应保留；
4. 后续字段含义确认后，可以从 `unknown` 移到正式字段；
5. 移动时必须更新文档和测试。

---

## 5. 字段可信度

使用：

```python
FieldConfidence.CONFIRMED
FieldConfidence.INFERRED
FieldConfidence.UNKNOWN
FieldConfidence.RESERVED
```

字段可信度应在文件格式文档中体现。

---

## 6. 字段新增策略

新增字段通常是兼容变更。

要求：

1. 更新数据模型文档；
2. 更新对应文件格式文档；
3. 更新导出测试；
4. 如影响公开 API，更新 `api-design.md`；
5. 若新增字段来自 unknown 解释，记录实现笔记。

---

## 7. 字段删除策略

字段删除通常是破坏性变更。

要求：

1. 0.x 阶段可以调整，但必须记录 CHANGELOG；
2. 1.0 后删除公开字段必须先 Deprecated；
3. 删除前至少保留一个兼容周期；
4. 必要时新增 ADR。

---

## 8. 字段重命名策略

字段重命名视为破坏性变更。

推荐流程：

```text
1. 新增新字段
2. 保留旧字段并标记 Deprecated
3. 文档说明迁移方式
4. 后续版本删除旧字段
```

---

## 9. DataFrame 导出字段策略

默认 DataFrame 字段应与模型字段一致。

建议：

1. `SecurityId` 导出为标准字符串；
2. `Enum` 导出为 value；
3. `date/datetime` 保持可识别类型；
4. `raw/unknown/reserved` 默认保留为 dict；
5. 可通过参数展开嵌套字段。

---

## 10. Schema 稳定等级

| 等级 | 含义 |
|---|---|
| Stable | 字段名和单位稳定 |
| Experimental | 可能调整 |
| Internal | 不保证兼容 |
| Deprecated | 即将废弃 |

---

## 11. 文件格式破解演进

当未知字段被确认时：

1. 更新 `file-format-specs/`；
2. 更新模型；
3. 更新 parser；
4. 更新测试；
5. 更新 `implementation-notes.md`；
6. 如影响公开 API，更新 `api-design.md`。

---

## 12. 测试要求

1. 模型字段存在性测试；
2. 字段单位转换测试；
3. raw/unknown 保留测试；
4. 导出字段名测试；
5. 字段重命名兼容测试；
6. schema 变更应有回归测试。
