# TDXLocalKit CI 策略

> 本文档定义 TDXLocalKit 的持续集成检查流程、测试矩阵和可选依赖测试策略。

---

## 1. CI 目标

1. 保证核心测试通过；
2. 保证代码风格一致；
3. 保证核心包不依赖 pandas；
4. 保证路径识别可靠；
5. 保证新增 parser 不破坏已有行为；
6. 保证可选依赖按需测试；
7. 保证发布前构建成功。

---

## 2. CI 分层

| 层级 | 说明 | 默认运行 |
|---|---|---|
| quick test | 单元测试 | 是 |
| lint | ruff 检查 | 是 |
| type check | mypy/pyright | 是或后续启用 |
| integration | 小 fixture 集成测试 | 是 |
| optional export | pandas/polars/arrow | matrix |
| performance | 性能测试 | 手动 |
| build | 构建 wheel | 发布前 |

---

## 3. 推荐命令

```bash
pytest tests/unit
pytest tests/integration
ruff check .
ruff format --check .
python -m build
```

可选：

```bash
pytest tests/performance -m performance
```

---

## 4. Python 版本矩阵

初期建议：

```text
3.10
3.11
3.12
```

---

## 5. 可选依赖矩阵

```text
base
pandas
polars
arrow
all
```

base 环境必须验证：

```text
import tdxlocalkit
parser parse
```

且不得需要 pandas。

---

## 6. 测试分类 marker

建议 pytest markers：

```ini
markers =
    integration: integration tests
    performance: performance tests
    optional: optional dependency tests
    slow: slow tests
```

---

## 7. fixture 策略

CI 只能使用：

```text
tests/fixtures/
```

禁止依赖：

```text
开发者本机通达信目录
网络下载数据
私有真实样本
```

---

## 8. 性能测试

性能测试默认不在每次 CI 运行。

触发方式：

```text
手动触发
发布前触发
本地运行
```

---

## 9. 发布前 CI

发布前必须通过：

```text
[ ] unit tests
[ ] integration tests
[ ] lint
[ ] type check
[ ] optional dependency tests
[ ] build
```

---

## 10. 后续待补充

1. GitHub Actions 配置；
2. coverage 阈值；
3. mypy 严格程度；
4. 多系统矩阵；
5. 发布自动化。
