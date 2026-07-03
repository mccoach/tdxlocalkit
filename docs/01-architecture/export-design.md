# TDXLocalKit 导出设计草案

> 本文档定义 pandas、polars、arrow、json 等导出能力的设计原则。  
> 核心 parser 和 domain 层不得强制依赖这些导出库。

---

## 1. 设计目标

导出层应满足：

1. 核心包不强制依赖 pandas；
2. 支持 pandas / polars / pyarrow / json；
3. 未安装可选依赖时给出清晰错误；
4. 导出不改变原始 records；
5. 字段名与数据模型保持一致；
6. 明确 `raw`、`unknown`、`reserved` 的处理策略；
7. 支持 `ParseResult.to_pandas()` 等便捷方法。

---

## 2. 模块位置

```text
tdxlocalkit/export/
├── __init__.py
├── common.py
├── pandas.py
├── polars.py
├── arrow.py
└── json.py
```

---

## 3. 可选依赖

建议 extras：

```text
tdxlocalkit[pandas]
tdxlocalkit[polars]
tdxlocalkit[arrow]
tdxlocalkit[all]
```

未安装依赖时错误示例：

```text
Optional dependency pandas is required. Install with: pip install "tdxlocalkit[pandas]"
```

---

## 4. 导出入口

### 4.1 ParseResult 方法

```python
result.to_pandas()
result.to_polars()
result.to_arrow()
```

### 4.2 独立函数

```python
from tdxlocalkit.export import to_pandas, to_polars, to_arrow, to_jsonable

df = to_pandas(records)
```

---

## 5. Dataclass 转换规则

导出前应先将模型转换为普通 dict。

规则：

1. dataclass 使用 `dataclasses.asdict` 或自定义浅转换；
2. `Enum` 转换为标准值或名称；
3. `date` / `datetime` 保持原类型或转 ISO 字符串，视导出目标而定；
4. `SecurityId` 默认转标准字符串；
5. 嵌套 dict 保留或展开，取决于参数。

---

## 6. raw / unknown / reserved 处理策略

默认策略：

| 字段 | 默认处理 |
|---|---|
| `raw` | 保留为 dict |
| `unknown` | 保留为 dict |
| `reserved` | 保留为 dict |
| `raw_bytes` | 默认不导出，除非 `include_raw_bytes=True` |

可选展开：

```python
to_pandas(records, flatten_unknown=True)
```

展开后字段命名：

```text
unknown.unknown_8
raw.raw_open
reserved.reserved_1
```

或使用下划线：

```text
unknown_unknown_8
raw_raw_open
reserved_reserved_1
```

初期建议默认不展开，以避免列爆炸。

---

## 7. pandas 导出

```python
def to_pandas(records, *, flatten_unknown: bool = False):
    ...
```

要求：

1. 延迟 import pandas；
2. 未安装时报清晰错误；
3. 不在 parser 中 import pandas；
4. 日期字段应尽量保留为 pandas 可识别类型；
5. `SecurityId` 转为标准字符串。

---

## 8. polars 导出

```python
def to_polars(records, *, flatten_unknown: bool = False):
    ...
```

要求：

1. 延迟 import polars；
2. 字段规则与 pandas 保持一致；
3. 嵌套 dict 兼容性需测试。

---

## 9. arrow 导出

```python
def to_arrow(records, *, flatten_unknown: bool = False):
    ...
```

要求：

1. 延迟 import pyarrow；
2. 尽量生成稳定 schema；
3. 对嵌套字段需要明确处理；
4. 初期可先支持扁平字段。

---

## 10. JSON 导出

```python
def to_jsonable(records):
    ...
```

要求：

1. 不依赖第三方库；
2. `date` / `datetime` 转 ISO 字符串；
3. `Enum` 转 value；
4. `SecurityId` 转标准字符串；
5. `bytes` 转 hex 或 base64，需明确参数。

---

## 11. output 参数

高层 API 可支持：

```python
tdx.marketdata.daily("sh.600519", output="records")
tdx.marketdata.daily("sh.600519", output="pandas")
tdx.marketdata.daily("sh.600519", output="polars")
```

默认：

```text
output="records"
```

支持值：

| output | 返回 |
|---|---|
| records | 内部模型列表 |
| result | ParseResult |
| pandas | pandas DataFrame |
| polars | polars DataFrame |
| arrow | pyarrow Table |
| json | JSON-compatible list[dict] |

---

## 12. 测试要求

1. 未安装 pandas 时核心包可导入；
2. 未安装 pandas 调用 `to_pandas` 报清晰错误；
3. 安装 pandas 后导出成功；
4. `SecurityId` 字段导出为标准字符串；
5. 日期字段正确；
6. raw/unknown 不丢失；
7. 导出不修改原始 records。

---

## 13. 后续待确认

1. raw/unknown 默认是否展开；
2. DataFrame 列顺序是否稳定；
3. bytes 字段导出格式；
4. arrow schema 是否强约束；
5. 嵌套字段在 polars 中如何表达。
