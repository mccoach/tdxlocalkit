# ADR-0002：Parser 不依赖 pandas

## 状态

Accepted

---

## 背景

TDXLocalKit 的核心职责是解析通达信本地文件，并提供稳定的数据模型。

在 Python 数据处理生态中，pandas 很常用，但如果 parser 默认依赖 pandas，会带来以下问题：

1. 增加核心包安装体积；
2. 增加依赖复杂度；
3. 不适合仅需要解析对象或轻量运行环境的用户；
4. 不利于支持 polars、pyarrow 等其他导出方式；
5. DataFrame 不适合表达复杂的 `raw`、`unknown`、`metadata`、`warnings`；
6. 会让底层 parser 与数据分析工具耦合。

因此需要明确 parser 是否可以依赖 pandas，以及默认返回什么类型。

---

## 备选方案

### 方案一：Parser 默认返回 pandas DataFrame

示例：

```python
df = parser.parse(path)
```

优点：

- 对数据分析用户方便；
- 表格结构直观；
- 可直接用于常见分析流程。

缺点：

- 强制依赖 pandas；
- 不适合嵌套结构；
- 不方便保留 warning、metadata、unknown 字段；
- 对非 pandas 用户不友好；
- 影响核心包轻量性。

---

### 方案二：Parser 默认返回 list

示例：

```python
records = parser.parse(path)
```

优点：

- 简单；
- 不依赖 pandas；
- 容易理解。

缺点：

- 无法统一携带 metadata；
- 无法统一携带 warnings；
- 不利于错误和诊断信息表达；
- 各 parser 返回结构可能不一致；
- 后续导出适配缺少统一入口。

---

### 方案三：Parser 默认返回 ParseResult，导出层可选支持 pandas

示例：

```python
result = parser.parse(path)
records = result.records
warnings = result.warnings
metadata = result.metadata
```

DataFrame 转换通过：

```python
result.to_pandas()
```

或：

```python
from tdxlocalkit.export import to_pandas

df = to_pandas(result.records)
```

优点：

- 核心 parser 不依赖 pandas；
- 可以统一携带 records、metadata、warnings、errors；
- 保留 raw 和 unknown 字段更自然；
- 可同时支持 pandas、polars、arrow；
- 符合底层 SDK 定位。

缺点：

- 比直接返回 DataFrame 多一层；
- 用户需要理解 `ParseResult`。

---

## 决策

采用方案三：

1. Parser 默认返回 `ParseResult`；
2. Parser 和 domain 层不得直接依赖 pandas；
3. pandas、polars、pyarrow 等导出能力放在 `export/` 层；
4. pandas 等第三方库作为可选依赖；
5. 高层 API 可以通过 `output` 参数返回不同格式，但默认仍返回内部模型或 records。

---

## 原因

TDXLocalKit 的核心价值是稳定解析和保留原始信息，而不是绑定某一个数据分析库。

`ParseResult` 更适合表达解析结果：

- `records`：解析记录；
- `metadata`：文件元信息；
- `warnings`：非致命问题；
- `errors`：错误信息；
- `source`：源文件；
- `spec`：FileSpec；
- `elapsed_ms`：解析耗时。

DataFrame 是导出视图，而不是核心解析模型。

---

## 影响

1. 所有 parser 默认返回 `ParseResult`；
2. `ParseResult.records` 保存解析记录；
3. `ParseResult.metadata` 保存解析元信息；
4. `ParseResult.warnings` 保存非致命问题；
5. pandas/polars/arrow 转换放到 `export/` 层；
6. 可选依赖通过 extras 提供：

```text
tdxlocalkit[pandas]
tdxlocalkit[polars]
tdxlocalkit[arrow]
tdxlocalkit[all]
```

7. 核心包安装不应强制安装 pandas；
8. 测试中应验证未安装 pandas 时核心 parser 可正常运行。

---

## 后续事项

1. 确定 `ParseResult` 的最终字段；
2. 实现 `to_pandas()`、`to_polars()`、`to_arrow()`；
3. 在 `testing-strategy.md` 中覆盖可选依赖测试；
4. 在 `api-design.md` 中说明 `output` 参数；
5. 确保 parser 测试不 import pandas。
