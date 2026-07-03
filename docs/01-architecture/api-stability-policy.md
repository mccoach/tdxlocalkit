# TDXLocalKit API 稳定性策略

> 本文档定义公开 API、实验 API、内部 API 和废弃 API 的管理方式。

---

## 1. API 稳定性等级

| 等级 | 含义 |
|---|---|
| Stable | 稳定 API，承诺兼容 |
| Experimental | 实验 API，可能调整 |
| Internal | 内部 API，不保证兼容 |
| Deprecated | 即将废弃 |

---

## 2. Stable API

Stable API 包括：

1. 文档中公开推荐的 API；
2. `tdxlocalkit.__init__` 导出的核心入口；
3. `TdxLocal` 的稳定方法；
4. 1.0 后标记稳定的 parser API；
5. 公开数据模型字段。

Stable API 变更要求：

1. 不得随意删除；
2. 参数新增应提供默认值；
3. 返回结构变化需谨慎；
4. 破坏性变更需 major 版本；
5. 需更新 CHANGELOG。

---

## 3. Experimental API

Experimental API 用于尚未稳定的功能，例如：

```text
1. 复权计算初版
2. 批量读取初版
3. storage
4. plugin
5. CLI
```

要求：

1. 文档明确标注 Experimental；
2. 可以在 0.x 阶段调整；
3. 调整需记录 CHANGELOG；
4. 用户不应依赖长期兼容。

---

## 4. Internal API

Internal API 包括：

```text
1. 私有函数
2. 下划线开头对象
3. 内部 helper
4. parser 内部解包函数
5. 临时兼容工具
```

不保证兼容。

---

## 5. Deprecated API

废弃流程：

```text
1. 标记 Deprecated
2. 文档说明替代方案
3. 调用时发 warning
4. 保留至少一个版本周期
5. 后续删除
```

warning 类型可使用：

```python
DeprecationWarning
```

---

## 6. 0.x 阶段规则

在 0.x 阶段：

1. API 尚未完全稳定；
2. 可以调整公开 API；
3. 但必须更新文档；
4. 破坏性变化必须写 CHANGELOG；
5. 重大 API 方向变化应新增 ADR。

---

## 7. 1.0 后规则

1. Stable API 保持兼容；
2. 破坏性变化必须 major 版本；
3. Deprecated API 不应立即删除；
4. 字段删除、重命名需迁移期；
5. Parser 返回结构不应随意变化。

---

## 8. 标注方式

文档中可标注：

```markdown
> Stability: Experimental
```

代码中可使用注释或装饰器：

```python
__api_stability__ = "experimental"
```

后续可考虑：

```python
@experimental
def daily_adjusted(...):
    ...
```

---

## 9. 测试要求

1. Stable API 应有集成测试；
2. Deprecated API 应测试 warning；
3. Experimental API 文档应标注；
4. 公开 API 删除前应有迁移说明。
