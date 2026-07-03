# TDXLocalKit 文档目录

TDXLocalKit 是一个用于解析和访问通达信本地数据文件的 Python SDK。

本目录用于保存项目的技术架构、API 设计、数据模型、文件格式说明、开发规范和架构决策记录。

---

## 1. 文档索引

| 文档 | 说明 |
|---|---|
| `architecture.md` | 项目总体技术架构与长期开发规范 |
| `api-design.md` | 对外 API 设计草案 |
| `data-models.md` | 核心数据模型草案 |
| `development-guideline.md` | 开发规范 |
| `extension-guide.md` | 扩展指南 |
| `roadmap.md` | 项目路线图 |
| `testing-strategy.md` | 测试策略 |
| `project-status.md` | 当前项目状态总览，每轮开发结束前更新 |
| `dev-plan.md` | 可执行开发计划 |
| `task-board.md` | 任务看板 |
| `ai-handoff.md` | AI 对话上下文丢失后的交接文档 |
| `implementation-notes.md` | 实现过程笔记 |
| `known-issues.md` | 已知问题与待确认事项 |
| `repository-design.md` | Repository 与 Service 设计 |
| `export-design.md` | pandas/polars/arrow/json 导出设计 |
| `logging-design.md` | 日志、warning 与异常使用规则 |
| `strict-mode.md` | 严格模式行为设计 |
| `schema-policy.md` | 字段、schema 与导出字段稳定性策略 |
| `fixture-policy.md` | 测试样本管理策略 |
| `compatibility.md` | Python、路径、系统、编码和通达信版本兼容性策略 |
| `release-process.md` | 版本发布流程 |
| `performance-baseline.md` | 性能基准记录策略 |
| `api-stability-policy.md` | API 稳定性分级与兼容规则 |
| `ci.md` | 持续集成策略 |
| `file-format-specs/` | 通达信本地文件格式说明 |
| `adr/` | 架构决策记录 |

---

## 2. 项目定位

TDXLocalKit 是通达信本地数据解析 SDK，目标是：

1. 稳定解析通达信本地数据文件；
2. 提供统一的数据模型；
3. 支持证券档案、行情、板块、基本面、交易日历、除权除息等领域；
4. 不强制依赖 pandas；
5. 支持原始解析与高层查询两种使用方式；
6. 面向长期维护和扩展。

---

## 3. 重要设计约定

### 3.1 TDX 根目录

TDX 根目录是通达信安装目录或本地数据根目录。

根目录名称由用户自定义，不固定。

TDXLocalKit 不通过目录名称识别根目录，而是通过固定子目录结构识别：

```text
{tdx_root}/
├── T0002/hq_cache/
└── vipdoc/
```

其中：

- `T0002/hq_cache/` 为行情缓存目录；
- `vipdoc/` 为 K 线数据目录。

示例：

```python
from tdxlocalkit import TdxLocal

tdx = TdxLocal("D:/your_tdx_path")
```

如果用户传入了 `vipdoc`、`T0002/hq_cache` 等子目录，TDXLocalKit 会尝试自动向上识别根目录。

---

### 3.2 SecurityId 标准格式

证券唯一标识由市场和代码组成，不得只使用 6 位代码。

标准字符串形式：

```text
sh.600519
sz.000001
bj.920001
```

对应 TDX 文件 stem：

```text
sh600519
sz000001
bj920001
```

示例：

```python
SecurityId(market=Market.SH, code="600519")
str(sid)       # "sh.600519"
sid.tdx_stem   # "sh600519"
```

---

## 4. 文档维护原则

1. 重大架构变更必须更新 `architecture.md`；
2. 公开 API 变更必须更新 `api-design.md`；
3. 数据模型变更必须更新 `data-models.md`；
4. 新增文件格式必须在 `file-format-specs/` 下新增文档；
5. 重大决策必须新增 ADR；
6. 文档中的路径示例不得假设通达信根目录名称固定。

---

## 5. 推荐阅读顺序

### 5.1 新开发者或 AI 接续开发

```text
1. project-status.md
2. ai-handoff.md
3. task-board.md
4. dev-plan.md
5. architecture.md
6. development-guideline.md
7. adr/README.md
8. roadmap.md
9. testing-strategy.md
```

### 5.2 理解架构设计

```text
1. architecture.md
2. api-design.md
3. data-models.md
4. development-guideline.md
5. extension-guide.md
6. file-format-specs/README.md
7. adr/
```

### 5.3 准备实现 parser

```text
1. development-guideline.md
2. extension-guide.md
3. file-format-specs/对应文件.md
4. testing-strategy.md
5. fixture-policy.md
6. schema-policy.md
```
