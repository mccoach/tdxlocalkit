# TDXLocalKit 日志与 Warning 设计

> 本文档定义 TDXLocalKit 中日志、warning、ParseWarning 和异常的使用边界。

---

## 1. 设计目标

1. 不使用 `print` 输出内部信息；
2. 致命错误使用异常；
3. 非致命解析问题进入 `ParseResult.warnings`；
4. 用户路径自动修正使用 Python warning 机制；
5. debug 信息使用 `logging`；
6. 日志默认安静，不干扰上层应用；
7. 错误信息必须包含足够上下文。

---

## 2. 信息类型划分

| 类型 | 用途 | 机制 |
|---|---|---|
| 致命错误 | 无法继续执行 | raise Exception |
| 非致命解析问题 | 可继续解析但需提示 | ParseWarning |
| 用户可见行为提醒 | 自动路径修正等 | warnings.warn |
| 调试信息 | 开发排查 | logging |
| 普通结果 | API 返回 | return |

---

## 3. 禁止事项

禁止：

1. 在 parser 中 `print`；
2. 在 repository 中 `print`；
3. 用裸 `FileNotFoundError` 替代项目自定义错误；
4. 吞掉异常后静默返回空结果；
5. 用 logging 替代应进入 `ParseResult.warnings` 的解析问题；
6. 默认输出大量 debug 日志。

---

## 4. Exception 使用场景

应抛异常的情况：

```text
1. 文件不存在；
2. 文件无法读取；
3. 文件结构严重错误；
4. 解密失败；
5. 用户输入非法；
6. 根目录无法识别；
7. 多个根目录候选；
8. 不支持的文件格式。
```

示例：

```python
raise TdxFileNotFoundError(f"TDX file not found: {path}")
```

---

## 5. ParseWarning 使用场景

应进入 `ParseResult.warnings` 的情况：

```text
1. 未知字段非零；
2. 文件尾部异常但可继续；
3. 个别记录字段异常；
4. 日期非法但可跳过；
5. 编码回退；
6. 未知枚举值；
7. 记录数量不一致但可继续。
```

建议结构：

```python
@dataclass
class ParseWarning:
    code: str
    message: str
    context: dict[str, Any] | None = None
```

### 5.1 编码 fallback 当前实现状态

截至 2026-07-03，Phase 1.3 已实现编码 fallback 的底层能力。

实现位置：

```text
tdxlocalkit/io/encoding.py
tdxlocalkit/io/text_reader.py
```

当前底层 IO 返回：

```python
DecodedText(
    text=...,
    encoding=...,
    used_fallback=...,
)
```

当前策略：

1. `io/encoding.py` 不直接构造 `ParseWarning`；
2. `io/text_reader.py` 不直接依赖 parser 层；
3. fallback 事实通过 `DecodedText.used_fallback` 暴露；
4. 后续具体 parser 可以将 fallback 转换为：

```python
ParseWarning(
    code="ENCODING_FALLBACK",
    message="...",
    context={"encoding": "..."},
)
```

原因：

```text
ParseWarning 属于 parser 结果语义；
底层 IO 层只负责解码事实，不负责 parser warning 收集。
```

---

## 6. Python warning 使用场景

使用 `warnings.warn` 的情况：

```text
1. TDX 根目录自动修正；
2. Deprecated API 调用；
3. 实验 API 提醒；
```

示例：

```python
warnings.warn(
    "Input path was adjusted from ... to ...",
    TdxRootWarning,
    stacklevel=2,
)
```

### 6.1 当前实现状态

截至 2026-07-03，TDX 根目录自动修正 warning 已在 Phase 1.2 落地。

实现位置：

```text
tdxlocalkit/io/path_resolver.py
```

触发条件：

1. 用户传入 TDX 根目录的子目录，默认模式下向上修正；
2. 用户传入 TDX 根目录的父目录，默认模式下向下搜索直接子目录并找到唯一候选。

warning 类型：

```python
TdxRootWarning
```

实现使用：

```python
warnings.warn(..., TdxRootWarning, stacklevel=3)
```

warning 信息包含：

1. 原始输入路径；
2. 自动修正后的路径；
3. 搜索方向。

对应测试使用 `pytest.warns(TdxRootWarning)` 断言。

---

## 7. logging 使用场景

使用 `logging` 的情况：

```text
1. debug 级别的内部流程；
2. 文件扫描过程；
3. 性能耗时；
4. 缓存命中；
5. fallback 细节。
```

模块 logger：

```python
logger = logging.getLogger(__name__)
```

库代码不得调用：

```python
logging.basicConfig(...)
```

---

## 8. 日志级别建议

| 级别 | 用途 |
|---|---|
| DEBUG | 内部细节、文件扫描、缓存命中 |
| INFO | 重要流程节点，默认少用 |
| WARNING | 不建议常规使用，优先 ParseWarning |
| ERROR | 异常记录，通常由上层决定 |
| CRITICAL | 基本不用 |

---

## 9. 错误信息质量要求

错误信息应包含：

1. 输入路径或文件路径；
2. 期望格式；
3. 实际情况；
4. 可能原因；
5. 建议操作。

示例：

```text
Invalid TDX root: D:/data
Missing required features:
- T0002/hq_cache/
- vipdoc/
Please pass the TDX installation root or enable auto_locate.
```

---

## 10. 测试要求

1. 自动路径修正必须断言 `TdxRootWarning`；
2. parser warning 必须进入 `ParseResult.warnings`；
3. 不允许使用 `print`；
4. 无效路径不得抛裸 `FileNotFoundError`；
5. warning code 应可断言；
6. Deprecated API 应触发 warning。
