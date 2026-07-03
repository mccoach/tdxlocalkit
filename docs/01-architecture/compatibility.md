# TDXLocalKit 兼容性策略

> 本文档定义 TDXLocalKit 在 Python 版本、操作系统、路径、编码、通达信版本和文件缺失场景下的兼容性目标。

---

## 1. Python 版本

初期建议：

```text
Python >= 3.10
```

推荐开发环境：

```text
Python 3.11 或 3.12
```

---

## 2. 操作系统

目标支持：

| 系统 | 目标 |
|---|---|
| Windows | 主要支持 |
| Linux | 支持只读解析 |
| macOS | 支持只读解析 |

说明：

通达信主要运行于 Windows，但本地数据文件可在其他系统中被解析，因此 SDK 不应依赖 Windows 专属 API。

---

## 3. 路径兼容

必须支持：

```text
D:/tdx
D:\tdx
~/tdx
相对路径
中文路径
路径末尾空格
路径末尾斜杠
```

内部统一使用：

```python
pathlib.Path
```

### 3.1 当前实现状态

截至 2026-07-03，Phase 1.2 已实现基础路径规范化函数：

```python
normalize_path(path: str | Path) -> Path
```

实现位置：

```text
tdxlocalkit/io/filesystem.py
```

当前行为：

1. 支持 `str`；
2. 支持 `pathlib.Path`；
3. 字符串路径会执行首尾空格清理；
4. 支持 `~` 展开；
5. 支持相对路径解析为绝对路径；
6. 使用 `Path.resolve(strict=False)`，避免不存在路径泄露裸 `FileNotFoundError`；
7. 空字符串或非法类型会抛出项目自定义错误 `TdxRootNotFoundError`。

当前已通过测试覆盖：

```text
test_normalize_path_accepts_path_object
test_normalize_path_strips_string_input
test_normalize_path_rejects_empty_string
```

---

## 4. 根目录名称兼容

不得假设根目录名称。

以下都应支持：

```text
D:/new_tdx
C:/tdx
E:/通达信
D:/stock/tdx-data
/home/user/tdx
```

只要包含：

```text
T0002/hq_cache/
vipdoc/
```

即可识别为 TDX 根目录。

### 4.1 当前实现状态

截至 2026-07-03，根目录名称不固定规则已通过 Phase 1.2 单元测试验证。

已测试目录名包括：

```text
mytdx
通达信
random-name
tdx_data_2026
```

只要目录下同时存在：

```text
T0002/hq_cache/
vipdoc/
```

均可被 `TdxRootLocator` 识别为有效 TDX 根目录。

对应测试：

```text
test_root_name_is_not_fixed
```

---

## 5. 编码兼容

常见编码：

```text
GBK
GB2312
ANSI
UTF-8
```

文本读取应支持 fallback。

推荐顺序：

```text
gbk
utf-8
cp936
latin1
```

编码回退应记录 warning。

### 5.1 当前实现状态

截至 2026-07-03，Phase 1.3 已实现文本编码 fallback 初版。

实现位置：

```text
tdxlocalkit/io/encoding.py
tdxlocalkit/io/text_reader.py
```

默认编码顺序：

```python
("gbk", "utf-8", "cp936", "latin1")
```

核心对象：

```python
DecodedText
```

字段：

```python
text: str
encoding: str
used_fallback: bool
```

当前策略：

1. `decode_text_with_fallback()` 按编码列表顺序尝试解码；
2. 首个编码成功时 `used_fallback=False`；
3. 非首个编码成功时 `used_fallback=True`；
4. 全部编码失败时抛出 `TdxDecodeError`；
5. 空编码列表或空编码名抛出 `TdxValidationError`；
6. 底层 IO 不直接生成 `ParseWarning`，后续 parser 可根据 `DecodedText.used_fallback` 转换为 `ParseWarning(code="ENCODING_FALLBACK", ...)`。

当前已通过测试覆盖：

```text
tests/unit/io/test_encoding.py
tests/unit/io/test_text_reader.py
```

---

## 6. 市场文件兼容

不同用户目录中可能缺失部分市场文件。

例如：

```text
bjs.tnf 缺失
vipdoc/bj/lday 缺失
某只股票 day 文件缺失
```

策略：

| 场景 | 建议 |
|---|---|
| 根目录强特征缺失 | 根目录无效 |
| 次强特征缺失 | 诊断 warning |
| 单个市场 TNF 缺失 | Repository 可 warning 或跳过 |
| 单证券 day 缺失 | 查询时抛 `TdxFileNotFoundError` |
| bj 市场缺失 | 不影响 sh/sz |

---

## 7. 通达信版本兼容

风险：

1. 文件结构可能变化；
2. 新增字段；
3. 加密密钥变化；
4. 板块格式变化；
5. 新市场或新产品类型。

应对：

1. FileSpec 标注破解状态；
2. 保留 unknown 字段；
3. 增加样本覆盖；
4. 通过 warning 暴露异常；
5. 重大变化新增 ADR。

---

## 8. 文件占用与权限

可能情况：

```text
通达信正在运行
文件被占用
只读目录
权限不足
文件正在更新
```

策略：

1. 读取失败应给出清晰错误；
2. 不应写入通达信原始目录；
3. 缓存文件如需写入，应写到用户指定缓存目录；
4. 初期只做只读解析。

### 8.1 当前文件读取实现状态

截至 2026-07-03，Phase 1.3 已实现基础文件读取辅助函数。

实现位置：

```text
tdxlocalkit/io/filesystem.py
tdxlocalkit/io/binary_reader.py
```

当前能力：

1. 文件存在性检查；
2. 普通文件检查；
3. 文件大小读取；
4. 完整 bytes 读取；
5. 二进制 range 读取；
6. 固定长度记录迭代。

错误策略：

| 场景 | 当前错误 |
|---|---|
| 文件不存在 | `TdxFileNotFoundError` |
| 路径不是普通文件 | `TdxFileNotFoundError` |
| 文件读取失败 | `TdxFileFormatError` |
| range 读取越界或不足 | `TdxFileFormatError` |
| 参数非法 | `TdxValidationError` |

当前实现避免向项目 API 泄露裸 `FileNotFoundError`。

---

## 9. 中文路径

必须测试中文路径，例如：

```text
tests/fixtures/通达信/
```

要求：

1. 根目录识别正常；
2. 文件读取正常；
3. 错误信息正常显示；
4. 不因编码导致路径失败。

### 9.1 当前实现状态

截至 2026-07-03，中文路径已在 Phase 1.2 根目录识别测试中覆盖。

当前测试通过构造以下路径验证：

```text
{tmp_path}/通达信/
```

并验证其可被识别为有效 TDX 根目录，也可从其子目录自动向上修正。

---

## 10. 兼容性测试

测试矩阵建议：

| 维度 | 用例 |
|---|---|
| 路径分隔符 | `/` 和 `\` |
| 根目录名称 | 英文、中文、随机名 |
| 市场缺失 | 缺失 bj |
| 文件缺失 | 缺失 day |
| 编码 | GBK、UTF-8 |
| 系统 | Windows、Linux |
| Python | 3.10、3.11、3.12 |

---

## 11. 非目标

初期不保证：

1. 实时读取正在写入的文件；
2. 自动修复损坏文件；
3. 支持所有通达信历史版本；
4. 支持账户相关文件；
5. 支持网络下载数据。
