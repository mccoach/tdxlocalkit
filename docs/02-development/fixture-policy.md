# TDXLocalKit 测试样本管理策略

> 本文档定义测试 fixture 的来源、类型、脱敏、目录结构、提交规则和维护方式。

---

## 1. 设计目标

1. 支持 parser 正确性测试；
2. 支持异常文件测试；
3. 支持路径识别测试；
4. 支持回归测试；
5. 避免依赖开发者本机通达信目录；
6. 避免提交敏感信息；
7. 支持 synthetic fixture 和真实脱敏 fixture 并存。

---

## 2. fixture 类型

| 类型 | 说明 | 是否可提交 |
|---|---|---|
| synthetic | 人工构造的最小合法样本 | 可以 |
| malformed | 人工构造的异常样本 | 可以 |
| anonymized-real | 真实脱敏样本 | 谨慎提交 |
| private-real | 本地真实样本 | 不提交 |
| performance | 大文件性能样本 | 默认不提交 |

---

## 3. 推荐目录结构

```text
tests/fixtures/
├── tdx_root_minimal/
├── tdx_root_sample/
├── malformed/
├── path_cases/
│   ├── one_valid_root/
│   ├── multi_roots/
│   ├── not_a_root/
│   └── random_name_root/
├── security/
├── fundamental/
├── block/
├── calendar/
├── corporate_action/
└── marketdata/
```

---

## 4. 最小 TDX 根目录 fixture

```text
tests/fixtures/tdx_root_minimal/
├── T0002/
│   └── hq_cache/
│       ├── shs.tnf
│       ├── szs.tnf
│       ├── bjs.tnf
│       └── needini.dat
└── vipdoc/
    ├── sh/
    │   └── lday/
    │       └── sh600519.day
    ├── sz/
    │   └── lday/
    └── bj/
        └── lday/
```

---

## 5. synthetic fixture 原则

synthetic fixture 应：

1. 尽量小；
2. 只包含测试所需字段；
3. 文件结构必须符合格式规则；
4. 记录值应可读、可断言；
5. 明确写入构造说明；
6. 可使用脚本生成。

建议放置生成脚本：

```text
tests/fixtures/generate_fixtures.py
```

---

## 6. malformed fixture 原则

malformed fixture 用于测试异常处理。

示例：

```text
1. 文件过短；
2. 文件大小不能被记录长度整除；
3. 非法日期；
4. 非法 code；
5. 编码错误；
6. 记录数不一致；
7. 空文件。
```

---

## 7. 真实样本脱敏规则

真实通达信样本通常是公开市场数据，但仍应注意：

1. 不提交账户相关文件；
2. 不提交用户配置文件；
3. 不提交包含本机路径、用户名、账户的文件；
4. 不提交超大文件；
5. 必要时裁剪记录；
6. 保留文件结构特征。

---

## 8. 不得依赖本机路径

测试中禁止：

```text
D:/new_tdx
C:/tdx
E:/通达信
真实安装目录
```

应统一使用：

```python
Path(__file__).parent / "../fixtures/..."
```

---

## 9. 根目录名称测试

必须构造不同名称的根目录：

```text
mytdx/
通达信/
random-name/
tdx_data_2026/
```

只要包含：

```text
T0002/hq_cache/
vipdoc/
```

均应被识别为合法根目录。

---

## 10. golden file 策略

后续可引入 golden file，用于锁定解析输出。

建议：

```text
tests/fixtures/golden/
├── tnf_shs_expected.json
├── day_sh600519_expected.json
└── needini_expected.json
```

规则：

1. golden file 必须小；
2. 更新 golden file 需要说明原因；
3. 字段变更需同步更新 schema 文档；
4. 不能用 golden file 掩盖错误实现。

---

## 11. 性能样本策略

大文件性能样本默认不提交仓库。

可使用：

```text
tests/performance/data/
```

并加入 `.gitignore`。

性能测试应允许通过环境变量指定真实样本路径：

```text
TDXLOCALKIT_PERF_ROOT=D:/your_tdx_path
```

---

## 12. fixture 文档

建议为复杂 fixture 增加说明：

```text
tests/fixtures/README.md
```

内容包括：

1. fixture 来源；
2. 是否 synthetic；
3. 包含哪些证券；
4. 预期记录数；
5. 字段预期值；
6. 构造脚本。

---

## 13. 测试要求

1. parser 测试不得依赖真实安装目录；
2. 每个 parser 至少有一个正常 fixture；
3. 每个 parser 至少有一个 malformed fixture；
4. 路径识别必须覆盖不同根目录名称；
5. unknown 字段保留应有 fixture 验证。
