# TDXLocalKit 发布流程

> 本文档定义 TDXLocalKit 的版本号、发布前检查、CHANGELOG、构建和发布流程。

---

## 1. 版本策略

采用语义化版本：

```text
MAJOR.MINOR.PATCH
```

示例：

```text
0.1.0
0.2.0
1.0.0
```

---

## 2. 0.x 阶段策略

在 0.x 阶段：

1. API 可以调整；
2. 破坏性变更必须记录 CHANGELOG；
3. 重大架构变化必须新增 ADR；
4. 文档必须跟随实现更新；
5. 不承诺完全兼容，但应尽量减少无谓变更。

---

## 3. 1.0 后策略

1. Stable API 保持兼容；
2. 破坏性变更需要 major 版本；
3. Deprecated API 至少保留一个 minor 版本；
4. 公开字段删除必须提前标记 Deprecated；
5. Parser 行为变化必须说明。

---

## 4. 版本规划

| 版本 | 目标 |
|---|---|
| v0.1 | 核心类型、根目录识别、TNF、DAY、needini |
| v0.2 | TdxLocal、高层 securities/daily/calendar API |
| v0.3 | block、fundamental、minute、gbbq、pandas 导出 |
| v0.4 | 复权、批量读取、性能优化 |
| v1.0 | API 稳定、文档完整、测试充分 |

---

## 5. 发布前检查清单

```text
[ ] 所有单元测试通过
[ ] 集成测试通过
[ ] ruff check 通过
[ ] 类型检查通过或已记录例外
[ ] 文档已更新
[ ] CHANGELOG 已更新
[ ] roadmap 状态已更新
[ ] project-status 已更新
[ ] task-board 已更新
[ ] 新增 parser 有 FileSpec
[ ] 新增 parser 有测试
[ ] 重大变更有 ADR
[ ] 可选依赖测试通过
[ ] 构建 wheel 成功
```

---

## 6. CHANGELOG 规则

CHANGELOG 应包含：

```text
Added
Changed
Deprecated
Removed
Fixed
Security
Docs
```

示例：

```markdown
## 0.1.0 - YYYY-MM-DD

### Added

- 新增 Market
- 新增 SecurityId
- 新增 TdxRootLocator

### Changed

- ...

### Fixed

- ...
```

---

## 7. Tag 规则

Git tag：

```text
v0.1.0
v0.2.0
v1.0.0
```

---

## 8. 构建流程

建议命令：

```bash
python -m build
```

产物：

```text
dist/*.tar.gz
dist/*.whl
```

---

## 9. 发布流程

初期可以只做本地发布测试：

```bash
pip install dist/tdxlocalkit-*.whl
```

后续如发布 PyPI：

```bash
twine upload dist/*
```

---

## 10. 发布后事项

```text
[ ] 更新 project-status.md
[ ] 更新 roadmap.md
[ ] 标记 task-board 已完成任务
[ ] 创建下一版本开发分支或计划
[ ] 记录发布问题
```
