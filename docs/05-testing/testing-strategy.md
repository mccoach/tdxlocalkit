# TDXLocalKit 测试策略

> 本文档定义 TDXLocalKit 的测试目标、测试分层、样本管理、解析器测试规范、路径识别测试、兼容性测试和回归测试要求。

---

## 1. 测试目标

TDXLocalKit 是通达信本地数据解析 SDK，测试目标包括：

1. 保证文件解析结果正确；
2. 保证未知字段不被丢弃；
3. 保证异常文件能够被明确识别；
4. 保证路径识别与根目录容错机制可靠；
5. 保证跨文件关联使用标准化 `SecurityId`；
6. 保证核心 parser 不依赖 pandas；
7. 保证新增解析器不破坏已有行为；
8. 保证高层 API 与底层 parser 行为一致；
9. 保证不同通达信版本或不同数据目录结构下具备基本兼容性。

---

## 2. 测试分层

TDXLocalKit 测试分为以下层级：

| 层级 | 说明 |
|---|---|
| 单元测试 | 测试单个 parser、model、工具函数、转换函数 |
| 集成测试 | 测试多个领域模块或真实目录结构下的联动行为 |
| 文件格式测试 | 针对具体通达信文件格式的结构、字段、校验规则测试 |
| 路径识别测试 | 测试 TDX 根目录自动识别、修正和错误诊断 |
| API 测试 | 测试 `TdxLocal` 高层 API 行为 |
| 导出测试 | 测试 pandas、polars、arrow 等可选导出能力 |
| 回归测试 | 防止已确认文件格式规则被破坏 |
| 性能测试 | 针对大文件读取、分钟线读取、批量读取等场景 |

---

## 3. 推荐测试目录结构

```text
tests/
├── unit/
│   ├── core/
│   ├── io/
│   ├── formats/
│   ├── domain/
│   │   ├── security/
│   │   ├── fundamental/
│   │   ├── block/
│   │   ├── calendar/
│   │   ├── corporate_action/
│   │   └── marketdata/
│   └── export/
├── integration/
│   ├── test_tdx_local.py
│   ├── test_security_marketdata_relation.py
│   ├── test_adjusted_daily.py
│   └── test_root_locator.py
├── fixtures/
│   ├── tdx_root_minimal/
│   ├── tdx_root_sample/
│   ├── malformed/
│   ├── security/
│   ├── fundamental/
│   ├── block/
│   ├── calendar/
│   ├── corporate_action/
│   └── marketdata/
└── performance/
    ├── test_day_reading_perf.py
    └── test_minute_reading_perf.py
```

---

## 4. 测试样本管理原则

### 4.1 样本类型

测试样本分为：

| 类型 | 说明 |
|---|---|
| 最小合法样本 | 用于验证 parser 基本功能 |
| 真实脱敏样本 | 用于验证真实文件兼容性 |
| 异常样本 | 用于验证错误处理 |
| 边界样本 | 用于验证空文件、短文件、尾部异常等 |
| 回归样本 | 用于锁定已确认解析规则 |
| 性能样本 | 用于大文件读取性能测试 |

---

### 4.2 样本脱敏

如测试样本来自真实通达信数据，应注意：

1. 不提交包含敏感个人信息的文件；
2. 不提交用户本地配置文件中可能包含账户、路径、用户名的信息；
3. 尽量使用公开市场数据；
4. 如需压缩样本，应保留文件结构和字段特征；
5. 对不可公开的大型样本，可仅在本地或 CI 私有环境使用。

---

### 4.3 样本目录结构

最小 TDX 根目录样本建议如下：

```text
tests/fixtures/tdx_root_minimal/
├── T0002/
│   └── hq_cache/
│       ├── shs.tnf
│       ├── szs.tnf
│       ├── bjs.tnf
│       ├── needini.dat
│       ├── infoharbor_block.dat
│       ├── tdxzs3.cfg
│       ├── gbbq
│       └── gbbq.map
└── vipdoc/
    ├── sh/
    │   ├── lday/
    │   │   └── sh600519.day
    │   ├── minline/
    │   │   └── sh600519.lc1
    │   └── fzline/
    │       └── sh600519.lc5
    ├── sz/
    │   ├── lday/
    │   ├── minline/
    │   └── fzline/
    └── bj/
        ├── lday/
        ├── minline/
        └── fzline/
```

注意：测试样本中的根目录名称可以是任意名称，不得依赖目录名判断是否为 TDX 根目录。

---

## 5. Parser 单元测试规范

每个 parser 至少应测试以下内容：

1. 正常解析；
2. 文件不存在；
3. 文件大小异常；
4. 文件头异常；
5. 记录数量计算；
6. 关键字段解析；
7. 编码处理；
8. warning 触发；
9. 未知字段保留；
10. metadata 生成；
11. ParseResult 结构；
12. 严格模式与非严格模式差异。

---

## 6. 各文件格式测试要求

### 6.1 TNF 文件测试

目标文件：

```text
T0002/hq_cache/shs.tnf
T0002/hq_cache/szs.tnf
T0002/hq_cache/bjs.tnf
```

测试内容：

1. 文件头为 50 字节；
2. 记录长度为 360 字节；
3. 文件大小满足 `(file_size - 50) % 360 == 0`；
4. 正确解析证券代码；
5. 正确解析证券名称；
6. 正确推断市场；
7. 正确构造 `SecurityId`；
8. 未知字段保留；
9. 异常记录触发 warning。

---

### 6.2 base.dbf 测试

目标文件：

```text
T0002/hq_cache/base.dbf
```

测试内容：

1. DBF 文件能正常打开；
2. 原始 DBF 字段名保留；
3. 基本字段映射正确；
4. 存疑字段进入 `unknown`；
5. 编码异常可回退；
6. 记录数与 DBF 头一致性校验；
7. 与证券档案关联时使用 `SecurityId`。

---

### 6.3 infoharbor_block.dat 测试

目标文件：

```text
T0002/hq_cache/infoharbor_block.dat
```

测试内容：

1. 板块定义解析；
2. 板块成分解析；
3. 成分数量校验；
4. 成分证券构造 `SecurityId`；
5. 板块代码和名称解析；
6. 原始字段保留；
7. 成分数量不一致时触发 warning。

---

### 6.4 tdxzs3.cfg 测试

目标文件：

```text
T0002/hq_cache/tdxzs3.cfg
```

测试内容：

1. 正常行解析；
2. 空行处理；
3. 字段数量校验；
4. 编码处理；
5. 层级关系构建；
6. 未知字段保留；
7. 异常行触发 warning。

---

### 6.5 needini.dat 测试

目标文件：

```text
T0002/hq_cache/needini.dat
```

测试内容：

1. 年份 section 解析；
2. `NUM` 字段解析；
3. `Y` 日期项解析；
4. `NUM` 与实际日期数量一致性；
5. 日期非法时 warning；
6. 周末判断；
7. 节假日判断；
8. 交易日判断；
9. 前一交易日和后一交易日计算。

---

### 6.6 gbbq 测试

目标文件：

```text
T0002/hq_cache/gbbq
```

测试内容：

1. Blowfish 解密；
2. 记录数读取；
3. 记录长度为 29 字节；
4. 文件大小满足 `decrypted_size == 4 + count * 29`；
5. category 解析；
6. 未知 category 保留；
7. `SecurityId` 构造；
8. 解密失败抛出 `TdxCryptoError`；
9. 格式异常抛出 `TdxFileFormatError`。

---

### 6.7 gbbq.map 测试

目标文件：

```text
T0002/hq_cache/gbbq.map
```

测试内容：

1. 有效记录格式为 `CCCCCCDDDD`；
2. 6 位证券代码解析；
3. 后 4 位字段保留；
4. 非法记录触发 warning；
5. 与 `gbbq` 的关联逻辑不丢失记录。

---

### 6.8 day 文件测试

目标路径：

```text
vipdoc/{market}/lday/{market}{code}.day
```

测试内容：

1. 记录长度为 32 字节；
2. 文件大小满足 `file_size % 32 == 0`；
3. 日期解析；
4. OHLC 价格转换；
5. 成交额解析；
6. 成交量解析；
7. 第 8 字段保留为 `unknown_8`；
8. `SecurityId.tdx_stem` 与文件名对应；
9. 读取最后 N 条；
10. 按日期范围读取。

---

### 6.9 minute 文件测试

目标路径：

```text
vipdoc/{market}/minline/{market}{code}.lc1
vipdoc/{market}/fzline/{market}{code}.lc5
```

测试内容：

1. `.lc1` 解析；
2. `.lc5` 解析；
3. 记录长度为 32 字节；
4. 日期时间转换；
5. OHLCV 字段解析；
6. 异常时间触发 warning；
7. 按起止日期读取；
8. 读取最后 N 条。

---

## 7. TDX 根目录识别测试

TDX 根目录识别是 TDXLocalKit 的重要入口能力，应单独测试。

### 7.1 正确根目录

```python
TdxRootLocator().locate("tests/fixtures/tdx_root_minimal")
```

预期：

- 返回该目录；
- 不触发自动修正 warning；
- 强特征全部满足。

---

### 7.2 子目录自动向上修正

应测试以下输入：

```text
{root}/vipdoc
{root}/vipdoc/sh
{root}/vipdoc/sh/lday
{root}/T0002
{root}/T0002/hq_cache
```

预期：

- 自动修正为 `{root}`；
- 发出 `TdxRootWarning`；
- 返回路径为根目录。

---

### 7.3 父目录自动向下搜索

应测试：

```text
tests/fixtures/
```

如果其中只有一个合法 TDX 根目录：

- 自动定位该目录；
- 发出 `TdxRootWarning`。

如果其中有多个合法 TDX 根目录：

- 抛出 `TdxRootAmbiguousError`；
- 错误信息列出候选目录。

---

### 7.4 无效路径

应测试：

```text
不存在的路径
普通空目录
缺少 T0002/hq_cache 的目录
缺少 vipdoc 的目录
```

预期：

- 抛出 `TdxRootNotFoundError`；
- 错误信息包含诊断信息；
- 不抛出裸 `FileNotFoundError`。

---

### 7.5 根目录名称不固定

应构造多个不同名称的测试目录：

```text
tests/fixtures/mytdx/
tests/fixtures/通达信/
tests/fixtures/random-name/
tests/fixtures/tdx_data_2026/
```

只要目录下存在：

```text
T0002/hq_cache/
vipdoc/
```

均应被识别为有效 TDX 根目录。

测试目的：

- 确保代码不依赖根目录名称；
- 确保 `TdxRootLocator` 仅根据子目录结构识别根目录。

### 7.6 当前实现状态

截至 2026-07-03，Phase 1.2 已完成 TDX 根目录识别单元测试。

测试文件：

```text
tests/unit/io/test_path_resolver.py
```

已覆盖测试项：

1. `normalize_path()` 接受 `Path` 对象；
2. `normalize_path()` 清理字符串首尾空格；
3. `normalize_path()` 拒绝空字符串；
4. 当前路径是有效根目录时直接返回；
5. 根目录名称不固定；
6. 中文路径；
7. 缺少 `T0002/hq_cache` 时不是有效根目录；
8. 缺少 `vipdoc` 时不是有效根目录；
9. `vipdoc` 子目录自动向上修正；
10. `vipdoc/sh` 子目录自动向上修正；
11. `vipdoc/sh/lday` 子目录自动向上修正；
12. `T0002` 子目录自动向上修正；
13. `T0002/hq_cache` 子目录自动向上修正；
14. 父目录直接子目录唯一根目录时自动向下定位；
15. 父目录下多个根目录时抛出 `TdxRootAmbiguousError`；
16. 普通空目录抛出 `TdxRootNotFoundError`；
17. 不存在路径抛出 `TdxRootNotFoundError`，不泄露裸 `FileNotFoundError`；
18. `strict=True` 不自动修正；
19. `locate(..., strict=True)` 可覆盖构造默认值；
20. `auto_locate=False` 不自动修正；
21. `locate(..., auto_locate=False)` 可覆盖构造默认值；
22. 诊断报告识别有效根目录；
23. 诊断报告列出缺失强特征；
24. 向上搜索深度受 `max_parent_depth` 限制；
25. 负数 `max_parent_depth` 被拒绝。

本轮本地验证结果：

```text
pytest：45 passed
ruff check .：All checks passed
ruff format --check .：26 files already formatted
```

---

## 7A. Reader 与 formats 工具测试当前实现状态

截至 2026-07-03，Phase 1.3 已新增 Reader 与 formats 工具测试。

新增 IO 测试：

```text
tests/unit/io/test_filesystem.py
tests/unit/io/test_binary_reader.py
tests/unit/io/test_encoding.py
tests/unit/io/test_text_reader.py
```

新增 formats 测试：

```text
tests/unit/formats/__init__.py
tests/unit/formats/test_fixed_binary.py
tests/unit/formats/test_ini_like.py
tests/unit/formats/test_kline_binary.py
```

迁移 domain/common 测试：

```text
tests/unit/domain/__init__.py
tests/unit/domain/common/__init__.py
tests/unit/domain/common/test_market.py
tests/unit/domain/common/test_security_id.py
```

已覆盖：

1. 文件存在性检查；
2. 路径是目录时抛项目自定义错误；
3. 文件大小读取；
4. bytes 读取；
5. 二进制 range 读取；
6. 固定长度记录迭代；
7. 固定记录文件大小对齐校验；
8. 固定记录数量计算；
9. bytes 切分为定长记录；
10. GBK 解码；
11. UTF-8 到 GBK fallback；
12. 解码失败抛 `TdxDecodeError`；
13. INI-like section/key/value 解析；
14. INI-like 非法行错误；
15. K 线 32 字节记录大小校验；
16. `Market` 测试位于 `tests/unit/domain/common/`；
17. `SecurityId` 测试位于 `tests/unit/domain/common/`。

本轮验证结果：

```text
pytest：112 passed
ruff check .：All checks passed
ruff format --check .：43 files already formatted
```

---

## 8. SecurityId 测试

### 8.1 标准格式

```python
SecurityId(Market.SH, "600519")
```

预期：

```text
str(sid) == "sh.600519"
sid.standard == "sh.600519"
sid.tdx_stem == "sh600519"
sid.filename("day") == "sh600519.day"
```

---

### 8.2 输入兼容性

应测试：

```text
sh.600519
sh600519
SH600519
600519.sh
600519.SH
```

预期全部归一化为：

```python
SecurityId(market=Market.SH, code="600519")
```

标准字符串输出为：

```text
sh.600519
```

---

### 8.3 非法输入

应测试：

```text
600519
xx.600519
sh.abc123
sh.60051
sh.6005199
600519
600519.xx
```

预期：

- 抛出 `TdxValidationError` 或专用 SecurityId 错误；
- 错误信息明确说明格式要求；
- 不静默推断市场。

---

## 9. 高层 API 测试

高层 API 测试对象：

```python
tdx = TdxLocal("tests/fixtures/tdx_root_minimal")
```

应测试：

```python
tdx.securities.all()
tdx.securities.by_market("sh")
tdx.securities.get("sh", "600519")
tdx.securities.get("sh.600519")

tdx.marketdata.daily("sh", "600519")
tdx.marketdata.daily("sh.600519")

tdx.calendar.is_trading_day("2026-02-06")

tdx.actions.by_security("sh", "600519")
tdx.actions.by_security("sh.600519")
```

要求：

1. 高层 API 接受标准字符串和 market/code 两种形式；
2. 内部统一归一化为 `SecurityId`；
3. 找不到文件时给出清晰错误；
4. 不隐藏底层 parser warning；
5. 可通过参数返回原始记录或内部模型。

---

## 10. 导出测试

导出层应作为可选依赖测试。

### 10.1 未安装依赖时

如果未安装 pandas：

```python
result.to_pandas()
```

应抛出清晰错误，例如：

```text
Optional dependency pandas is required. Install with tdxlocalkit[pandas].
```

不得在 import 核心包时直接失败。

---

### 10.2 安装依赖时

应测试：

```python
result.to_pandas()
result.to_polars()
result.to_arrow()
```

要求：

1. 字段名正确；
2. 日期类型正确；
3. 数值单位正确；
4. `raw` / `unknown` 的处理规则明确；
5. 不改变原始 records。

---

## 11. 错误与 warning 测试

所有自定义错误和 warning 应有测试覆盖。

| 类型 | 测试要求 |
|---|---|
| `TdxRootNotFoundError` | 无法定位根目录 |
| `TdxRootAmbiguousError` | 多个候选根目录 |
| `TdxRootWarning` | 自动修正根目录 |
| `TdxFileNotFoundError` | 文件不存在 |
| `TdxFileFormatError` | 文件结构异常 |
| `TdxDecodeError` | 编码失败 |
| `TdxCryptoError` | 解密失败 |
| `TdxValidationError` | 输入格式非法 |

要求：

1. 错误信息包含上下文；
2. warning 使用 warning 机制，不得使用 `print`；
3. 测试中应断言 warning 类型；
4. 不允许抛出无上下文的裸异常。

---

## 12. 回归测试策略

每确认一个文件格式规则，应加入回归测试。

回归测试重点：

1. 文件头长度；
2. 记录长度；
3. 字段偏移；
4. 字段单位；
5. 枚举值；
6. 价格转换系数；
7. 日期解析；
8. 加密解密结果；
9. 未知字段保留；
10. warning 行为。

当修复 bug 时，应先补充失败用例，再修复代码。

---

## 13. 性能测试策略

性能测试不要求每次本地开发都运行，但应在发布前运行。

### 13.1 日线文件

测试内容：

1. 单证券全量读取；
2. 单证券读取最后 N 条；
3. 按日期范围读取；
4. 批量读取多证券。

指标：

- 读取耗时；
- 内存占用；
- records 数量；
- 是否发生不必要的全量加载。

---

### 13.2 分钟线文件

测试内容：

1. `.lc1` 全量读取；
2. `.lc5` 全量读取；
3. 读取最后 N 条；
4. 按起止日期读取。

要求：

- 大文件读取应支持 iterator 或范围读取；
- 不应默认一次性读取全市场分钟线。

---

## 14. CI 测试建议

CI 可分为：

```text
quick test      # 单元测试，默认运行
format test     # lint/type check
integration     # 使用小样本根目录
optional export # pandas/polars/arrow 可选依赖
performance     # 手动触发
```

推荐命令：

```bash
pytest tests/unit
pytest tests/integration
pytest tests/unit tests/integration
pytest tests/performance -m performance
```

可选依赖测试应单独 matrix：

```text
base
pandas
polars
arrow
all
```

---

## 15. 测试覆盖率目标

初期建议：

| 模块 | 覆盖率目标 |
|---|---:|
| core | 90%+ |
| io | 85%+ |
| formats | 85%+ |
| domain parser | 80%+ |
| client | 75%+ |
| export | 70%+ |

覆盖率不是唯一目标。对于解析器，更重要的是：

- 样本覆盖；
- 异常覆盖；
- 字段规则覆盖；
- 回归样本覆盖。

---

## 16. 禁止事项

测试中禁止：

1. 依赖开发者本机真实通达信安装目录；
2. 假设根目录名称固定；
3. 只测试 happy path；
4. 为了通过测试而丢弃未知字段；
5. 在 parser 测试中依赖 pandas；
6. 使用网络下载测试数据作为默认测试；
7. 用 `print` 替代 warning 断言；
8. 忽略异常文件测试；
9. 修改文件格式规则而不更新测试；
10. 新增 parser 而不新增样本或 mock 样本。

---

## 17. 后续待完善事项

1. 确定测试样本授权与脱敏策略；
2. 确定是否引入 golden file 测试；
3. 确定 CI 是否运行真实样本集；
4. 确定性能基准阈值；
5. 确定 type check 工具；
6. 确定 lint 工具；
7. 确定覆盖率门槛是否强制执行。
