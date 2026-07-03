# ADR：架构决策记录

本目录用于记录 TDXLocalKit 项目中的重要架构决策。

ADR 是 Architecture Decision Record 的缩写。

---

## 1. ADR 的目的

TDXLocalKit 是面向长期维护的底层 SDK。

项目中一些决策会长期影响：

- 目录结构；
- 模块边界；
- Parser 返回值；
- 数据模型；
- 依赖策略；
- 文件格式治理；
- 错误处理；
- API 兼容性；
- 后续扩展方式。

这些决策不应只存在于口头讨论或代码实现中，而应通过 ADR 记录下来，便于后续维护、复盘和调整。

---

## 2. 何时需要新增 ADR

出现以下情况时，应新增 ADR：

1. 调整顶层目录结构；
2. 修改 Parser 返回结构；
3. 修改 Market 或 SecurityId 设计；
4. 新增大型领域模块；
5. 引入强依赖；
6. 修改公开 API；
7. 改变未知字段处理策略；
8. 改变 FileSpec 或破解状态管理策略；
9. 改变缓存或存储方案；
10. 引入插件系统；
11. 引入数据库查询引擎；
12. 修改 TDX 根目录识别策略；
13. 改变文件格式破解状态判断标准；
14. 改变核心错误与 warning 策略。
15. 选择项目构建工具或依赖管理方式；
16. 选择测试、Lint、类型检查工具；
17. 确定 Repository 与 Service 的边界；
18. 确定 DataFrame 导出字段展开策略；
19. 确定复权计算公式和处理规则；
20. 确定 DBF reader 第三方依赖；
21. 确定 CLI 是否纳入正式发布包。

---

## 3. ADR 命名规则

文件命名：

```text
0001-title.md
0002-title.md
0003-title.md
```

要求：

1. 编号递增；
2. 编号不复用；
3. 文件名使用小写英文和连字符；
4. 标题应能表达决策主题；
5. 被废弃的 ADR 不删除，而是标记为 `Superseded` 或 `Deprecated`。

示例：

```text
0001-use-domain-layered-architecture.md
0002-parser-does-not-depend-on-pandas.md
0003-security-id-is-market-plus-code.md
0004-use-filespec-and-crack-status.md
0005-preserve-unknown-fields.md
0006-tdx-root-auto-locate.md
```

---

## 4. ADR 状态

| 状态 | 含义 |
|---|---|
| Proposed | 提议中，尚未最终采用 |
| Accepted | 已接受，当前有效 |
| Superseded | 已被后续 ADR 替代 |
| Deprecated | 已废弃，不建议继续使用 |

---

## 5. ADR 模板

```markdown
# ADR-XXXX：标题

## 状态

Proposed / Accepted / Superseded / Deprecated

---

## 背景

描述问题背景、约束和为什么需要做决策。

---

## 备选方案

### 方案一：名称

优点：

- ...

缺点：

- ...

### 方案二：名称

优点：

- ...

缺点：

- ...

---

## 决策

描述最终采用的方案。

---

## 原因

解释为什么采用该方案。

---

## 影响

列出对代码、文档、测试、API、兼容性的影响。

---

## 后续事项

列出后续需要补充、验证或监控的工作。
```

---

## 6. 当前 ADR 列表

| 编号 | 文件 | 标题 | 状态 |
|---|---|---|---|
| ADR-0001 | `0001-use-domain-layered-architecture.md` | 采用领域分层架构 | Accepted |
| ADR-0002 | `0002-parser-does-not-depend-on-pandas.md` | Parser 不依赖 pandas | Accepted |
| ADR-0003 | `0003-security-id-is-market-plus-code.md` | SecurityId 使用 market + code | Accepted |
| ADR-0004 | `0004-use-filespec-and-crack-status.md` | 使用 FileSpec 与破解状态管理文件格式 | Accepted |
| ADR-0005 | `0005-preserve-unknown-fields.md` | 未知字段不得丢弃 | Accepted |
| ADR-0006 | `0006-tdx-root-auto-locate.md` | TDX 根目录自动识别与容错机制 | Accepted |

---

## 6A. 建议后续 ADR

| 编号 | 标题 | 触发时机 |
|---|---|---|
| ADR-0007 | 项目构建工具与依赖管理策略 | 工程初始化前 |
| ADR-0008 | 测试、Lint 与类型检查工具策略 | 工程初始化前 |
| ADR-0009 | Repository 与 Service 边界 | Phase 2 前 |
| ADR-0010 | 导出层字段展开策略 | Phase 3 前 |
| ADR-0011 | 复权计算策略 | 实现复权前 |
| ADR-0012 | 缓存策略 | Phase 4 前 |
| ADR-0013 | DBF 读取依赖选择 | 实现 base.dbf 前 |
| ADR-0014 | CLI 是否纳入正式包 | Phase 5 前 |
| ADR-0015 | 插件机制策略 | 引入插件前 |

---

## 7. 维护规则

1. ADR 一旦创建，不应随意改写历史背景；
2. 如果决策被替代，应新增 ADR，并将旧 ADR 标记为 `Superseded`；
3. 文档、代码、测试应与 Accepted 状态的 ADR 保持一致；
4. 如果实际实现偏离 ADR，应先更新 ADR 或新增 ADR；
5. 架构文档应引用或反映当前 Accepted ADR 的结论。
