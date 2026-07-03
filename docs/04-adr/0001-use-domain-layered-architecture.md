# ADR-0001：采用领域分层架构

## 状态

Accepted

---

## 背景

通达信本地数据包含多类文件：

- 证券档案；
- 基本面；
- 板块；
- 交易日历；
- 除权除息；
- 日线行情；
- 分钟线行情；
- 未来未知文件。

这些文件虽然以不同格式存储，但它们之间存在明显的领域关系。例如：

- 证券档案是行情、基本面、板块成分、除权除息的基础；
- 日线行情与除权除息共同参与复权计算；
- 板块文件需要与证券档案关联；
- 交易日历会影响行情查询、日期范围过滤和前后交易日计算。

如果项目仅按文件名堆叠 parser，随着文件数量增加，业务边界会逐渐混乱。

因此需要决定项目的整体组织方式。

---

## 备选方案

### 方案一：单一 parsers 目录

目录示例：

```text
parsers/
├── tnf.py
├── base_dbf.py
├── infoharbor_block.py
├── tdxzs3.py
├── needini.py
├── gbbq.py
├── day.py
└── minute.py
```

优点：

- 初期实现简单；
- 文件少时容易理解；
- 查找 parser 直观。

缺点：

- 文件增多后会变成脚本集合；
- 领域模型缺少归属；
- 跨文件关系难以组织；
- 高层 API 难以设计；
- 不适合长期维护。

---

### 方案二：按文件格式分层

目录示例：

```text
binary/
text/
dbf/
encrypted/
kline/
```

优点：

- 文件格式抽象清晰；
- 便于复用通用读取逻辑；
- parser 的底层结构类似。

缺点：

- 业务领域边界不清晰；
- 同一领域文件会散落多个目录；
- 不利于构建领域模型、repository、service；
- 高层 API 仍然需要额外组织领域逻辑。

---

### 方案三：领域分层架构

目录示例：

```text
tdxlocalkit/
├── core/
├── io/
├── formats/
├── domain/
│   ├── common/
│   ├── security/
│   ├── fundamental/
│   ├── block/
│   ├── calendar/
│   ├── corporate_action/
│   └── marketdata/
├── client/
├── export/
└── storage/
```

优点：

- 领域边界清晰；
- 每个领域可以放置模型、parser、repository、service；
- 有利于跨文件关联；
- 有利于长期扩展；
- 有利于高层 API 设计；
- 通用格式能力仍可放在 `formats/` 复用。

缺点：

- 初期目录结构较复杂；
- 需要明确依赖规则；
- 新增功能时需要先判断所属领域。

---

## 决策

采用方案三：领域分层架构。

核心结构为：

```text
core       # 核心抽象、错误、FileSpec、ParseResult
io         # 文件系统、路径识别、底层读取
formats    # 通用文件格式抽象
domain     # 具体业务领域
client     # 对外统一入口
export     # 可选导出适配
storage    # 缓存和存储扩展
```

具体文件解析器应归属到对应领域模块中，而不是集中放到单一 `parsers/` 目录。

---

## 原因

TDXLocalKit 的定位是长期维护的通达信本地数据解析 SDK，而不是一次性脚本集合。

领域分层架构更适合表达通达信数据之间的关系：

- `security` 负责证券档案和证券分类；
- `marketdata` 负责日线、分钟线等行情；
- `corporate_action` 负责除权除息、股本变迁和复权；
- `block` 负责板块定义和成分；
- `calendar` 负责交易日历；
- `fundamental` 负责基本面快照。

这种结构使 parser、model、repository 和 service 都有清晰归属。

---

## 影响

1. 项目采用 `domain/` 作为业务领域主目录；
2. 每个领域模块可包含：
   - `models.py`
   - `enums.py`
   - parser 文件
   - `repository.py`
   - `service.py`
   - `spec.py`
3. `formats/` 只放通用格式抽象；
4. `io/` 只放底层文件系统、读取和路径识别能力；
5. `client/` 提供统一入口 `TdxLocal`；
6. 禁止 `core`、`io`、`formats` 依赖具体业务领域；
7. 新增文件解析器时，应优先判断所属领域。

---

## 后续事项

1. 在 `architecture.md` 中维护项目目录结构；
2. 在 `architecture.md` 中维护文件与领域模块映射表；
3. 在 `extension-guide.md` 中说明新增 parser 流程；
4. 为新增领域模块补充 ADR；
5. 在测试中按领域组织测试目录。
