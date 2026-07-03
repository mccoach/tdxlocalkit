# ADR-0006：TDX 根目录自动识别与容错机制

## 状态

Accepted

---

## 背景

通达信本地数据目录层级较深，典型结构如下：

```text
{root}/
├── T0002/
│   └── hq_cache/
└── vipdoc/
```

其中 `{root}` 表示用户自定义的通达信安装目录或本地数据根目录。

根目录名称不固定，可能是：

```text
D:/new_tdx
C:/tdx
E:/通达信
D:/stock/tdx-data
/home/user/tdx
```

也可以是任何用户自定义名称。

但根目录下的关键子目录结构相对固定：

```text
T0002/hq_cache/
vipdoc/
```

用户在初始化 `TdxLocal` 时，可能传入错误的路径层级，例如：

- 传入了 `vipdoc` 子目录；
- 传入了 `T0002/hq_cache` 子目录；
- 传入了 `vipdoc/sh/lday` 更深层目录；
- 传入了磁盘根目录或上级目录；
- 路径末尾含空格；
- 使用了反斜杠或相对路径。

如果程序直接抛出 `FileNotFoundError`，用户无法判断是路径层级错误还是文件真的不存在，调试体验很差。

因此需要决定 TDXLocalKit 是否应提供根目录自动识别与容错机制。

---

## 备选方案

### 方案一：不做容错，路径错误直接报错

用户必须精确传入根目录。

示例：

```python
tdx = TdxLocal("D:/your_tdx_path")
```

如果用户传入：

```python
tdx = TdxLocal("D:/your_tdx_path/vipdoc")
```

则直接报错。

优点：

- 实现简单；
- 行为严格；
- 不会误修正路径。

缺点：

- 用户体验差；
- 错误信息容易不清晰；
- 上层应用需要重复实现路径判断；
- 普通用户不一定知道应该传入哪一层目录。

---

### 方案二：仅规范化路径，不自动搜索

对传入路径做：

- 展开 `~`；
- 解析相对路径；
- strip 首尾空格；
- 统一 `Path`；
- 检查路径是否存在。

如果不是根目录，则报出清晰诊断信息。

优点：

- 比方案一友好；
- 不会误修正；
- 实现成本较低。

缺点：

- 用户仍需要手动修改路径；
- 无法自动处理常见的子目录输入；
- 上层应用仍可能需要额外容错。

---

### 方案三：规范化 + 自动向上/向下搜索

执行以下流程：

```text
1. 规范化路径
2. 检测当前路径是否是 TDX 根目录
3. 如果是 → 直接使用
4. 如果不是 → 向上搜索父目录
5. 向上找不到 → 向下搜索直接子目录
6. 找到唯一候选 → 自动使用并发出 warning
7. 找到多个候选 → 抛出 AmbiguousError
8. 完全找不到 → 抛出 NotFoundError 并附带诊断信息
```

优点：

- 用户体验最好；
- 覆盖大多数常见错误；
- 上层应用不需要重复实现；
- 不会静默修正，因为有 warning；
- 多候选时不会擅自选择。

缺点：

- 实现略复杂；
- 极少数情况下可能找到非预期目录；
- 需要明确搜索边界，避免性能问题。

---

## 决策

采用方案三。

TDXLocalKit 提供 `TdxRootLocator`，用于 TDX 根目录定位与验证。

`TdxLocal` 初始化时默认启用自动识别：

```python
tdx = TdxLocal("D:/your_tdx_path")
```

并提供控制参数：

```python
tdx = TdxLocal("D:/your_tdx_path", auto_locate=False)
tdx = TdxLocal("D:/your_tdx_path", strict=True)
```

---

## 根目录识别规则

### 强特征

以下两个子目录必须同时存在，才能确认是有效 TDX 根目录：

| 特征路径（相对根目录） | 说明 |
|---|---|
| `T0002/hq_cache/` | 行情缓存目录 |
| `vipdoc/` | K 线数据目录 |

### 次强特征

以下路径存在时可提升置信度：

| 特征路径（相对根目录） | 说明 |
|---|---|
| `T0002/hq_cache/shs.tnf` | 沪市证券档案 |
| `T0002/hq_cache/szs.tnf` | 深市证券档案 |
| `T0002/hq_cache/needini.dat` | 节假日文件 |
| `vipdoc/sh/lday/` | 沪市日线目录 |
| `vipdoc/sz/lday/` | 深市日线目录 |

注意：所有路径都是相对于根目录的路径，根目录名称本身不参与匹配。

---

## 自动修正行为

`TdxRootLocator` 应执行：

```text
1. 规范化路径（展开 ~、解析相对路径、strip 空格、统一 Path）
2. 检测当前路径是否满足强特征
3. 如果满足 → 返回当前路径
4. 如果不满足 → 向上搜索，最多 4 级父目录
5. 向上找到唯一候选 → 返回候选，并发出 TdxRootWarning
6. 向上找不到 → 向下搜索直接子目录，仅搜索 1 层
7. 向下找到唯一候选 → 返回候选，并发出 TdxRootWarning
8. 找到多个候选 → 抛出 TdxRootAmbiguousError
9. 完全找不到 → 抛出 TdxRootNotFoundError，并附带诊断信息
```

---

## 错误与 warning

新增错误类型：

```python
class TdxRootError(TdxError): ...
class TdxRootNotFoundError(TdxRootError): ...
class TdxRootAmbiguousError(TdxRootError): ...
```

新增 warning：

```python
class TdxRootWarning(TdxWarning): ...
```

要求：

1. 自动修正时必须发出 `TdxRootWarning`；
2. 多候选时必须抛出 `TdxRootAmbiguousError`；
3. 完全找不到时必须抛出 `TdxRootNotFoundError`；
4. 错误信息必须包含原始路径和诊断信息；
5. 不得只抛出裸 `FileNotFoundError`。

---

## 模块位置

根目录识别相关组件放在：

```text
tdxlocalkit/io/path_resolver.py
```

包含：

- `TdxRootLocator`
- `TdxRootDiagnostic`
- `TdxRootCandidate`

错误类型定义在：

```text
tdxlocalkit/core/errors.py
```

---

## 原因

TDXLocalKit 是底层通用包。

根目录识别是所有高层 API 的入口能力，上层应用不应重复实现路径容错逻辑。

通达信根目录名称不固定，但关键子目录结构固定，因此通过子目录特征识别是合理且稳定的。

同时，通过控制搜索深度、多候选报错、自动修正 warning，可以在用户体验和安全性之间取得平衡。

---

## 影响

1. `TdxLocal.__init__` 增加 `auto_locate` 和 `strict` 参数；
2. 新增 `tdxlocalkit/io/path_resolver.py`；
3. 新增根目录相关错误和 warning；
4. `architecture.md` 增加根目录识别机制章节；
5. `api-design.md` 增加路径容错说明；
6. `development-guideline.md` 增加路径处理规范；
7. `testing-strategy.md` 增加根目录识别测试；
8. 所有文档不得暗示根目录名称固定；
9. FileSpec 和文件格式文档中的路径必须是相对根目录的路径。

---

## 后续事项

1. 实现 `TdxRootLocator`；
2. 实现 `TdxRootDiagnostic`；
3. 编写根目录识别单元测试；
4. 编写自动修正 warning 测试；
5. 编写多候选报错测试；
6. 编写根目录名称不固定测试；
7. 在 CLI 或诊断工具中复用 `TdxRootDiagnostic`；
8. 如果未来通达信目录结构变化，应更新强特征和次强特征；
9. 若未来支持非通达信数据源，应考虑引入 DataRootLocator 抽象。
