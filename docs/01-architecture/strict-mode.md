# TDXLocalKit 严格模式设计

> 本文档定义 `strict=True` 在根目录识别、parser、repository 和高层 API 中的行为。

---

## 1. 设计目标

严格模式用于需要高确定性和强校验的场景。

目标：

1. 减少自动容错；
2. 尽早暴露异常；
3. 避免静默跳过问题；
4. 便于测试和数据校验；
5. 保持默认模式对普通用户友好。

---

## 2. 参数位置

### 2.1 TdxLocal

```python
tdx = TdxLocal("D:/your_tdx_path", strict=True)
```

### 2.2 Parser

```python
result = parser.parse(path, strict=True)
```

### 2.3 Repository

Repository 可从 `TdxContext.strict` 继承。

---

## 3. 根目录识别中的 strict

| 场景 | 默认模式 | strict=True |
|---|---|---|
| 当前路径就是根目录 | 成功 | 成功 |
| 输入 vipdoc 子目录 | 自动向上修正 + warning | 抛 `TdxRootNotFoundError` |
| 输入父目录 | 自动向下搜索 + warning | 抛 `TdxRootNotFoundError` |
| 多候选 | 抛 `TdxRootAmbiguousError` | 抛 `TdxRootAmbiguousError` |
| 无效路径 | 抛 `TdxRootNotFoundError` | 抛 `TdxRootNotFoundError` |

### 3.1 当前实现状态

截至 2026-07-03，根目录识别中的 `strict=True` 行为已在 Phase 1.2 落地。

实现位置：

```text
tdxlocalkit/io/path_resolver.py
```

测试位置：

```text
tests/unit/io/test_path_resolver.py
```

已验证行为：

1. 当前路径就是有效 TDX 根目录时，`strict=True` 成功返回；
2. 输入 `vipdoc` 子目录时，`strict=True` 不自动向上修正，抛出 `TdxRootNotFoundError`；
3. 输入父目录时，`strict=True` 不自动向下搜索，抛出 `TdxRootNotFoundError`；
4. `strict=True` 不触发 `TdxRootWarning`；
5. `TdxRootLocator(strict=True).locate(path)` 与 `TdxRootLocator().locate(path, strict=True)` 均支持；
6. `strict=True` 优先于默认自动定位行为。

对应测试包括：

```text
test_strict_mode_does_not_adjust_subdirectory
test_locate_strict_argument_overrides_constructor_default
```

---

## 4. Parser 中的 strict

| 场景 | 默认模式 | strict=True |
|---|---|---|
| 文件不存在 | error | error |
| 文件大小严重错误 | error | error |
| 文件尾部多余字节 | warning 或 error | error |
| 记录数量不一致 | warning | error |
| 个别记录 code 非法 | warning，可保留或跳过 | error |
| 日期非法 | warning | error |
| high < low | warning | error |
| unknown 字段非零 | warning | warning |
| 编码回退 | warning | warning 或 error，视 parser 定义 |
| 未知枚举值 | warning 并保留 | warning 或 error，视场景 |

---

## 5. unknown 字段非零是否 strict error

原则：

```text
未知字段非零不应默认在 strict=True 下报错。
```

原因：

1. unknown 字段本来就可能承载未破解信息；
2. 非零不代表文件错误；
3. 如果 strict 下直接报错，会阻碍样本研究。

因此建议：

```text
unknown 字段非零始终 warning，不直接 error。
```

除非 FileSpec 明确某字段必须为 0。

---

## 6. Repository 中的 strict

Repository 在 strict 模式下：

1. 不静默忽略缺失文件；
2. 不自动跳过异常记录；
3. 对输入参数更严格；
4. 保留 parser warnings；
5. 文件缺失抛异常，不返回空列表，除非 API 明确允许。

---

## 7. 高层 API 中的 strict

```python
tdx = TdxLocal(root, strict=True)
```

会影响：

```text
1. 根目录定位；
2. repository 行为；
3. parser 调用；
4. 缺失文件处理。
```

但不应影响：

```text
1. DataFrame 导出；
2. SecurityId 标准输出；
3. 用户显式指定的 output。
```

---

## 8. 测试要求

1. strict 下子目录不自动修正；
2. 非 strict 下子目录自动修正并 warning；
3. strict 下异常文件抛 error；
4. 非 strict 下可恢复问题进入 warnings；
5. unknown 非零 strict 下仍为 warning；
6. Repository 继承 TdxLocal strict 设置。

---

## 9. 后续待确认

1. 编码回退在 strict 下是否应 error；
2. 未知枚举值在 strict 下是否应 error；
3. 缺失可选文件是否应允许 fallback；
4. 各 parser 是否需要单独 strict 策略表。
